have moved readme type stuff over into the [project website](https://statespace.dev/) and/or the [project discussions](https://github.com/statespacedev/starid/discussions)

## Project blogs

This site is one of our blogs. DECWAR is also our blog, published separately at decwarorg.blogspot.com. Treat it as a sibling publication when making decisions about this project's site, content, and publishing. Posts can be imported from their public pages with `scripts/import_decwar_posts.py`; it scrapes page HTML, does not use the Blogger API or feed, removes links and URLs back to DECWAR, preserves sanitized markup as HTML rather than Markdown, and uses the lead paragraph as a homepage excerpt. Embedded Blogger images are downloaded, converted to WebP in `assets/images/blog/`, and linked locally; the first image is also used as the homepage thumbnail. Importing images requires `cwebp` on `PATH`.

```sh
python3 scripts/import_decwar_posts.py https://decwarorg.blogspot.com/YYYY/MM/post.html
```

Add `--dry-run` to inspect a post's title, date, and destination without writing files or downloading images.

## Website development

The site is built with Jekyll and deployed to GitHub Pages by GitHub Actions when changes are pushed to `main`. Pull requests run the same build without deploying.

Install Ruby 3.4, then run:

```sh
bundle install
bundle exec jekyll serve
```

Commit the generated `Gemfile.lock` so local and Actions builds use the same dependency versions.

GitHub Pages should use **GitHub Actions** as its publishing source.

The site favicon is the SVG at `assets/favicon.svg`, linked from `_includes/head.html`.
