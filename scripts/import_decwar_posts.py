#!/usr/bin/env python3
"""Import one or more public DECWAR post pages into the Jekyll _posts folder."""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import sys
import subprocess
import tempfile
from urllib.error import URLError
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen


BLOG_HOST = "decwarorg.blogspot.com"
SOURCE_HOSTS = {BLOG_HOST, f"www.{BLOG_HOST}"}
PROJECT_DIR = Path(__file__).resolve().parents[1]
POSTS_DIR = PROJECT_DIR / "_posts"
IMAGE_DIR = PROJECT_DIR / "assets" / "images" / "blog"
IMAGE_URL_PREFIX = "/assets/images/blog/"
MAX_IMAGE_BYTES = 100 * 1024 * 1024
VOID_ELEMENTS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}
ALLOWED_TAGS = {
    "a",
    "abbr",
    "b",
    "blockquote",
    "br",
    "caption",
    "code",
    "dd",
    "del",
    "div",
    "dl",
    "dt",
    "em",
    "figcaption",
    "figure",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "hr",
    "i",
    "img",
    "li",
    "ol",
    "p",
    "pre",
    "q",
    "s",
    "small",
    "span",
    "strong",
    "sub",
    "sup",
    "table",
    "tbody",
    "td",
    "tfoot",
    "th",
    "thead",
    "tr",
    "u",
    "ul",
}
SKIP_CONTENT_TAGS = {"form", "iframe", "object", "script", "style", "svg"}
ALLOWED_ATTRIBUTES = {
    "alt",
    "cite",
    "colspan",
    "height",
    "href",
    "rowspan",
    "scope",
    "src",
    "title",
    "width",
}
SOURCE_URL_PATTERN = re.compile(
    rf"(?<![\w@])(?:https?://)?(?:www\.)?{re.escape(BLOG_HOST)}(?:/[^\s<]*)?",
    re.IGNORECASE,
)
IMAGE_URL_PATTERN = re.compile(
    r"https?://(?:blogger\.googleusercontent\.com|(?:[a-z0-9-]+\.)+bp\.blogspot\.com)/[^\s\"'<>)]+",
    re.IGNORECASE,
)
IMAGE_VARIANT_PATTERN = re.compile(
    r"^(?:s\d+|w\d+(?:-h\d+)?(?:-[a-z0-9-]+)*)$",
    re.IGNORECASE,
)


class PostPageParser(HTMLParser):
    def __init__(self, page_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.title: str | None = None
        self.published: str | None = None
        self.description: str | None = None
        self.summary: str | None = None
        self.body_parts: list[str] = []
        self._summary_parts: list[str] = []
        self._capturing_body = False
        self._capturing_summary = False
        self._body_depth = 0
        self._anchor_stack: list[bool] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "meta":
            if attributes.get("property") == "og:title":
                self.title = attributes.get("content")
            if attributes.get("property") == "og:description":
                self.description = attributes.get("content")
        if tag in {"abbr", "time"} and "datePublished" in attributes.get("itemprop", "").split():
            self.published = attributes.get("title") or attributes.get("datetime")

        classes = set(attributes.get("class", "").split())
        if not self._capturing_body and tag == "div" and {"post-body", "entry-content"} <= classes:
            self._capturing_body = True
            self._body_depth = 1
            return
        if not self._capturing_body:
            return

        if tag == "p" and not self.summary and not self._capturing_summary and not self._skip_depth:
            self._capturing_summary = True
            self._summary_parts = []
        if tag not in VOID_ELEMENTS:
            self._body_depth += 1
        if self._skip_depth:
            if tag not in VOID_ELEMENTS:
                self._skip_depth += 1
            return
        if tag in SKIP_CONTENT_TAGS:
            self._skip_depth = 1
            return

        if tag == "a":
            href = attributes.get("href") or ""
            self._anchor_stack.append(self._is_source_blog_link(href))
            if self._anchor_stack[-1]:
                return

        serialized = self._serialize_starttag(tag, attrs)
        if serialized:
            self.body_parts.append(serialized)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID_ELEMENTS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if not self._capturing_body:
            return

        if self._skip_depth:
            if tag not in VOID_ELEMENTS:
                self._skip_depth -= 1
                self._body_depth -= 1
            return

        if tag == "p" and self._capturing_summary:
            summary = " ".join("".join(self._summary_parts).split())
            self._capturing_summary = False
            if summary:
                self.summary = summary
        if tag == "div" and self._body_depth == 1:
            self._capturing_body = False
            self._body_depth = 0
            return

        strip_anchor = False
        if tag == "a" and self._anchor_stack:
            strip_anchor = self._anchor_stack.pop()
        if not strip_anchor and tag in ALLOWED_TAGS:
            self.body_parts.append(f"</{tag}>")
        if tag not in VOID_ELEMENTS:
            self._body_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._capturing_body and not self._skip_depth:
            clean_data = SOURCE_URL_PATTERN.sub("", data)
            if clean_data:
                if self._capturing_summary:
                    self._summary_parts.append(clean_data)
                self.body_parts.append(escape(clean_data, quote=False))

    def _is_source_blog_link(self, href: str) -> bool:
        target = urlsplit(urljoin(self.page_url, href))
        return target.hostname is not None and target.hostname.lower() in SOURCE_HOSTS

    @staticmethod
    def _serialize_starttag(tag: str, attrs: list[tuple[str, str | None]]) -> str:
        if tag not in ALLOWED_TAGS:
            return ""

        safe_attrs: list[str] = []
        for name, value in attrs:
            if name not in ALLOWED_ATTRIBUTES or value is None:
                continue
            if name in {"href", "src"}:
                scheme = urlsplit(value.strip()).scheme.lower()
                if scheme and scheme not in {"http", "https"}:
                    continue
            safe_attrs.append(f' {name}="{escape(value, quote=True)}"')
        return f"<{tag}{''.join(safe_attrs)}>"


def canonical_image_url(url: str) -> str:
    parsed = urlsplit(url)
    hostname = (parsed.hostname or "").lower()
    if parsed.scheme.lower() != "https" or not _is_image_host(hostname):
        raise ValueError(f"Unsupported Blogger image URL: {url}")
    if parsed.port not in {None, 443} or parsed.username or parsed.password:
        raise ValueError(f"Unsupported Blogger image URL: {url}")

    path_parts = parsed.path.split("/")
    if len(path_parts) > 1 and IMAGE_VARIANT_PATTERN.fullmatch(path_parts[-2]):
        path_parts.pop(-2)
    return urlunsplit(("https", hostname, "/".join(path_parts), "", ""))


def _is_image_host(hostname: str) -> bool:
    return hostname == "blogger.googleusercontent.com" or hostname.endswith(".bp.blogspot.com")


def _image_variant_rank(url: str) -> int:
    parts = urlsplit(url).path.split("/")
    if len(parts) < 2:
        return 0
    variant = parts[-2].lower()
    size_match = re.match(r"s(\d+)$", variant)
    if size_match:
        return int(size_match.group(1))
    dimensions_match = re.match(r"w(\d+)(?:-h(\d+))?", variant)
    if dimensions_match:
        return max(int(value) for value in dimensions_match.groups() if value)
    return 0


def _download_webp_image(url: str, destination: Path, encoder: str) -> None:
    request = Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; StateSpaceDevPostImporter/1.0)"},
    )
    with urlopen(request, timeout=30) as response:
        final_url = urlsplit(response.geturl())
        if not _is_image_host((final_url.hostname or "").lower()):
            raise ValueError(f"Blogger image redirected to an unsupported host: {response.geturl()}")
        if not response.headers.get_content_type().lower().startswith("image/"):
            raise ValueError(f"Image URL did not return an image: {url}")
        image_data = response.read(MAX_IMAGE_BYTES + 1)
    if len(image_data) > MAX_IMAGE_BYTES:
        raise ValueError(f"Image exceeds the {MAX_IMAGE_BYTES // (1024 * 1024)} MiB limit: {url}")

    with tempfile.TemporaryDirectory(dir=destination.parent) as temporary_dir:
        temporary_path = Path(temporary_dir)
        source_file = temporary_path / "source-image"
        webp_file = temporary_path / "converted.webp"
        source_file.write_bytes(image_data)
        result = subprocess.run(
            [encoder, "-quiet", "-q", "90", "-metadata", "none", str(source_file), "-o", str(webp_file)],
            capture_output=True,
            check=False,
            text=True,
        )
        if result.returncode:
            details = (result.stderr or result.stdout).strip()
            raise ValueError(f"WebP conversion failed for {url}: {details}")
        if not webp_file.is_file() or webp_file.stat().st_size == 0:
            raise ValueError(f"WebP conversion produced no output for {url}")
        webp_file.replace(destination)


def localize_image_references(
    texts: list[str],
    image_dir: Path = IMAGE_DIR,
) -> tuple[list[str], int]:
    variants_by_image: dict[str, set[str]] = {}
    for text in texts:
        for match in IMAGE_URL_PATTERN.finditer(text):
            url = match.group(0)
            canonical_url = canonical_image_url(url)
            variants_by_image.setdefault(canonical_url, set()).add(url)
    if not variants_by_image:
        return texts, 0

    encoder = shutil.which("cwebp")
    if encoder is None:
        raise FileNotFoundError("cwebp is required to convert embedded images to WebP")

    image_dir.mkdir(parents=True, exist_ok=True)
    replacements: dict[str, str] = {}
    converted_count = 0
    for canonical_url, variants in sorted(variants_by_image.items()):
        filename = f"{hashlib.sha256(canonical_url.encode('utf-8')).hexdigest()[:24]}.webp"
        destination = image_dir / filename
        if not destination.is_file() or destination.stat().st_size == 0:
            failures = []
            ordered_variants = sorted(variants, key=lambda url: (_image_variant_rank(url), url), reverse=True)
            for url in ordered_variants:
                try:
                    _download_webp_image(url, destination, encoder)
                except (OSError, URLError, ValueError) as error:
                    failures.append(f"{url}: {error}")
                else:
                    converted_count += 1
                    break
            else:
                raise ValueError(f"Could not download or convert image variants: {'; '.join(failures)}")
        local_url = f"{IMAGE_URL_PREFIX}{filename}"
        for url in variants:
            replacements[url] = local_url

    localized_texts = [
        IMAGE_URL_PATTERN.sub(lambda match: replacements[match.group(0)], text)
        for text in texts
    ]
    return localized_texts, converted_count


def first_image_reference(text: str) -> str | None:
    candidates = [
        (match.start(), match.group(1))
        for match in re.finditer(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', text, re.IGNORECASE)
    ]
    for match in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", text):
        destination = match.group(1).strip().split(maxsplit=1)[0].strip("<>")
        candidates.append((match.start(), destination))
    return min(candidates)[1] if candidates else None


def scrape_post(url: str) -> tuple[str, datetime, str, str, str]:
    parsed_url = urlsplit(url)
    if parsed_url.scheme not in {"http", "https"} or parsed_url.hostname not in SOURCE_HOSTS:
        raise ValueError(f"Expected a public post URL on {BLOG_HOST}: {url}")

    page_url = parsed_url._replace(query="", fragment="").geturl()
    request = Request(
        page_url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; StateSpaceDevPostImporter/1.0)"},
    )
    with urlopen(request, timeout=20) as response:
        html = response.read().decode(response.headers.get_content_charset() or "utf-8")

    parser = PostPageParser(page_url)
    parser.feed(html)
    parser.close()

    if not parser.title or not parser.published or not parser.body_parts:
        raise ValueError(f"Could not find the title, publication date, and post body at {page_url}")

    published = datetime.fromisoformat(parser.published.replace("Z", "+00:00"))
    summary = " ".join((parser.summary or parser.description or parser.title).split())
    if len(summary) > 220:
        summary = f"{summary[:217].rsplit(' ', 1)[0].rstrip(' ,;:')}..."
    body = "".join(parser.body_parts).strip()
    body = re.sub(r"<p>\s*(?:<span>\s*</span>\s*)*</p>", "", body, flags=re.IGNORECASE)
    path_slug = Path(unquote(urlsplit(page_url).path)).stem
    slug = re.sub(r"[^a-z0-9-]+", "-", path_slug.lower()).strip("-")
    if not slug:
        raise ValueError(f"Could not derive a post filename from {page_url}")
    return parser.title, published, slug, summary, body


def render_post(
    title: str,
    published: datetime,
    summary: str,
    body: str,
    thumbnail: str | None = None,
) -> str:
    thumbnail_field = f"thumbnail: {json.dumps(thumbnail)}\n" if thumbnail else ""
    front_matter = (
        "---\n"
        "layout: post\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"date: {json.dumps(published.isoformat())}\n"
        f"{thumbnail_field}"
        "---\n\n"
    )
    return (
        f"{front_matter}{summary}\n\n"
        '<div markdown="0">\n'
        "{% raw %}\n"
        f"{body}\n"
        "{% endraw %}\n"
        "</div>\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls", nargs="+", help="one or more public DECWAR post page URLs")
    parser.add_argument("--dry-run", action="store_true", help="show the destination without writing posts")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=POSTS_DIR,
        help="destination directory (defaults to the repository's _posts folder)",
    )
    args = parser.parse_args()

    try:
        posts = []
        for url in args.urls:
            title, published, slug, summary, body = scrape_post(url)
            destination = args.output_dir / f"{published:%Y-%m-%d}-{slug}.md"
            posts.append((destination, title, published, summary, body))

        destinations = [post[0] for post in posts]
        if len(set(destinations)) != len(destinations):
            raise ValueError("The supplied URLs resolve to duplicate post filenames")
        existing = [path for path in destinations if path.exists()]
        if existing and not args.dry_run:
            raise FileExistsError(f"Refusing to overwrite existing post: {existing[0]}")

        if not args.dry_run:
            localized_bodies, converted_count = localize_image_references([post[4] for post in posts])
            posts = [
                (destination, title, published, summary, body)
                for (destination, title, published, summary, _), body in zip(posts, localized_bodies)
            ]
            args.output_dir.mkdir(parents=True, exist_ok=True)
            print(f"Converted {converted_count} new image asset(s) to WebP.")
        for destination, title, published, summary, body in posts:
            if args.dry_run:
                print(f"{title} ({published.date()}): {destination}\n  Excerpt: {summary}")
            else:
                destination.write_text(
                    render_post(title, published, summary, body, first_image_reference(body)),
                    encoding="utf-8",
                )
                print(f"Imported {title}: {destination}")
    except (OSError, URLError, ValueError) as error:
        print(f"Import failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
