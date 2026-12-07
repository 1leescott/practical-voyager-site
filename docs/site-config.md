# Site configuration

Last reviewed: December 7, 2026.

## Platform

| Item | Setting |
|---|---|
| Address | https://thepracticalvoyager.com/ |
| Hosting | GoDaddy Managed WordPress |
| WordPress | 7.1.5 |
| Theme | Twenty Twenty-Five (default block theme, no custom child theme). The header and footer template parts were customized on December 6, 2026; see [design.md](design.md) and [`custom/`](../custom/). |
| Site title | The Practical Voyager |
| Tagline | Smart travel planning for every kind of trip. |
| Time zone | America/Chicago |
| Permalinks | Post name (`/%postname%/`) |
| Search engine visibility | Allowed (the "discourage search engines" box is unchecked) |
| Coming Soon page | Off |
| Front page | A static page, "Home" (page 46, served at `/`) |
| Blog | A regular page, "Blog" (page 47, at `/blog/`), not the WordPress posts page |
| Comments | On for posts |
| Author name on posts | "That TPV Guy" (display name only) |
| Author archives | Off: `/author/...` addresses redirect to the home page, and there is no author sitemap |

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
| Home | `/` (page slug `home-new`) | Static front page: tagline, short intro, latest posts, a few Rome food photos |
| Blog | `/blog/` | Every post, newest first, with topic links |
| Eats | `/eats/` | Food stories; for now a few Rome photos and "first story coming soon" |
| Gear | `/gear/` | What I pack; "coming soon" for now |
| Photos | `/photos/` | Trip photo gallery (Rome, May 2026) |
| Follow TPV | `/follow/` | Facebook, Instagram and X links |
| Get updates | `/get-updates/` | Email signup placeholder, "coming soon" (no form yet) |
| About | `/about/` | Who runs the site, what it covers, a note on gambling, contact and social links |
| Disclosure | `/disclosure/` | FTC-style disclosure, trademark line, responsible-gambling resources |
| Privacy Policy | `/privacy-policy/` | How the site handles information (effective December 6, 2026) |

## Categories

Cruises, Casino Offers & Loyalty, Family Trips, Tips, Eats, Gear. WordPress's default "Uncategorized" category still exists but is not used.

The Privacy Policy is published. The email signup form is not live yet (see [email-signup.md](email-signup.md)).

## Required lines on the site

These appear on posts and pages that discuss casino programs. See the compliance checklist in the editorial repo.

- Affiliate/commission disclosure (the site currently has no affiliate links; the footer says so)
- Trademark line: the cruise lines and casino programs named are trademarks of their respective owners, and the site is not affiliated with or endorsed by them
- Responsible-gambling line with the National Problem Gambling Helpline, 1-800-MY-RESET (1-800-697-3738)

## Branding notes

- The site name is "The Practical Voyager". Do not use another company's program or trademark names in the site's branding; naming a program inside a post is fine.
- Logo: navy "PV" monogram with compass points.
- Social handles: Facebook page "The Practical Voyager", Instagram @thepracticalvoyager, and X @PracticlVoyager. The X handle is spelled without the "a" in "Practical" on purpose; that is the real username.

## Custom code

There is no custom CSS, theme code or code snippet. The only customization is block markup in two template parts, the header and the footer. A copy lives in [`custom/template-parts/`](../custom/template-parts/) so changes show up as a diff. See [design.md](design.md) for what they contain and how to restore them.
