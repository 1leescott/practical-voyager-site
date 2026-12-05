# Site configuration

Last reviewed: December 5, 2026.

## Platform

| Item | Setting |
|---|---|
| Address | https://thepracticalvoyager.com/ |
| Hosting | GoDaddy Managed WordPress |
| WordPress | 7.1.5 |
| Theme | Twenty Twenty-Five (default block theme, no custom child theme yet) |
| Site title | The Practical Voyager |
| Tagline | Smart travel planning for every kind of trip. |
| Time zone | America/Chicago |
| Permalinks | Post name (`/%postname%/`) |
| Search engine visibility | Allowed (the "discourage search engines" box is unchecked) |
| Coming Soon page | Off |
| Comments | On for posts |

## Plugins

| Plugin | Version | Purpose |
|---|---|---|
| Yoast SEO | 29.0 | SEO titles, meta descriptions, XML sitemap, social cards |
| MailPoet | 5.47.0 | Email signup forms and newsletters |
| Akismet | installed | Comment spam filtering |

Plugins are installed through the WordPress dashboard. Keep them updated; check the Dashboard > Updates screen weekly.

## Pages

| Page | Slug | Purpose |
|---|---|---|
| About | `/about/` | Who runs the site, what it covers, a note on gambling, contact and social links |
| Disclosure | `/disclosure/` | FTC-style disclosure, trademark line, responsible-gambling resources |

A Privacy Policy page is required before the email signup goes live (see [email-signup.md](email-signup.md)).

## Required lines on the site

These appear on posts and pages that discuss casino programs. See the compliance checklist in the editorial repo.

- Affiliate/commission disclosure (the site currently has no affiliate links)
- Trademark line: the cruise lines and casino programs named are trademarks of their respective owners, and the site is not affiliated with or endorsed by them
- Responsible-gambling line with the National Problem Gambling Helpline, 1-800-MY-RESET (1-800-697-3738)

## Branding notes

- The site name is "The Practical Voyager". Do not use another company's program or trademark names in the site's branding; naming a program inside a post is fine.
- Logo: navy "PV" monogram with compass points.

## Custom code

There is no custom CSS, theme code or code snippet in use at this time. If any is added, it will live in a `custom/` folder in this repo with a note here saying where it is applied.
