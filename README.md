# The Practical Voyager: site

Configuration notes and tooling for [thepracticalvoyager.com](https://thepracticalvoyager.com), a travel-planning blog by Lee Scott ("Smart travel planning for every kind of trip"). The site runs on WordPress.

This repo is the **how the site is set up** repo. Related repos:

- [practical-voyager-content](https://github.com/1leescott/practical-voyager-content): Markdown backup of the published posts and pages (produced by the script below)
- [practical-voyager-editorial](https://github.com/1leescott/practical-voyager-editorial): style guide, compliance checklist, templates and research notes

## What's here

| Path | What it is |
|---|---|
| [`scripts/export_wp_to_markdown.py`](scripts/export_wp_to_markdown.py) | Exports published posts and pages to Markdown with front matter, using the public WordPress REST API. Keeps image captions, and can strip links to private accounts. Standard library only. |
| [`scripts/site_check.py`](scripts/site_check.py) | Health check: home page, sitemap, robots.txt and every published URL return 200; optional `http` to `https` redirect check. |
| [`tests/`](tests/) | Unit tests for the HTML to Markdown converter. |
| [`docs/site-config.md`](docs/site-config.md) | Platform, theme, plugins, permalinks, pages, categories, reading and discussion settings. |
| [`docs/design.md`](docs/design.md) | Colors, fonts, header and footer, page layouts, how covers are shown, image rules in short. |
| [`custom/template-parts/`](custom/template-parts/) | A copy of the live header and footer block markup (the only customization on the site). |
| [`docs/seo.md`](docs/seo.md) | SEO titles, meta descriptions, sharing images, sitemap and indexing notes. |
| [`docs/email-signup.md`](docs/email-signup.md) | Newsletter signup approach and what has to be true before it goes live. |
| [`docs/backup-runbook.md`](docs/backup-runbook.md) | How to re-run the Markdown backup and keep it current. |
| [`docs/launch-checklist.md`](docs/launch-checklist.md) | Site setup checklist and status. |

## Quick start

Python 3.9+ and nothing else (no dependencies, no login).

```bash
# Back up posts and pages to Markdown
python scripts/export_wp_to_markdown.py --site https://thepracticalvoyager.com --out export/content

# Check the live site
python scripts/site_check.py --check-http

# Run the tests
python -m unittest discover -s tests -v
```

The scripts only send read requests (`GET`). They never log in and never change the site.

## Licensing

Code in `scripts/` and `tests/` is MIT licensed (see [LICENSE](LICENSE)). The documentation is all rights reserved.
