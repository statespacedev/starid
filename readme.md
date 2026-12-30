have moved readme type stuff over into the [project website](https://statespace.dev/) and/or the [project discussions](https://github.com/statespacedev/starid/discussions)

## Website development

The site is built with Jekyll and deployed to GitHub Pages by GitHub Actions when changes are pushed to `main`. Pull requests run the same build without deploying.

Install Ruby 3.4, then run:

```sh
bundle install
bundle exec jekyll serve
```

Commit the generated `Gemfile.lock` so local and Actions builds use the same dependency versions.

GitHub Pages should use **GitHub Actions** as its publishing source.
