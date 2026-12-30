#!/usr/bin/env python3
"""Import one or more public DECWAR post pages into the Jekyll _posts folder."""

from __future__ import annotations

import argparse
from datetime import datetime
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.error import URLError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen


BLOG_HOST = "decwarorg.blogspot.com"
SOURCE_HOSTS = {BLOG_HOST, f"www.{BLOG_HOST}"}
POSTS_DIR = Path(__file__).resolve().parents[1] / "_posts"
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


def render_post(title: str, published: datetime, summary: str, body: str) -> str:
    front_matter = (
        "---\n"
        "layout: post\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"date: {json.dumps(published.isoformat())}\n"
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
            args.output_dir.mkdir(parents=True, exist_ok=True)
        for destination, title, published, summary, body in posts:
            if args.dry_run:
                print(f"{title} ({published.date()}): {destination}\n  Excerpt: {summary}")
            else:
                destination.write_text(
                    render_post(title, published, summary, body),
                    encoding="utf-8",
                )
                print(f"Imported {title}: {destination}")
    except (OSError, URLError, ValueError) as error:
        print(f"Import failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
