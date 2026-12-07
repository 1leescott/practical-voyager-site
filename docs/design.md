# Design and layout

Last reviewed: December 7, 2026. The redesign went live on December 6, 2026 on the Twenty Twenty-Five block theme. Nothing here uses custom CSS or a child theme.

## Look

| Item | Setting |
|---|---|
| Navy | `#0F294E`: headings, links, footer background |
| Gold | `#B8975A`: buttons ("Get updates", social buttons in the footer) |
| Cream | `#FDF9EE`: page background |
| Sand | `#F0E6D0`: thin borders and soft accents |
| Ink | `#1A2433`: body text |
| Headings | Literata |
| Body text | Manrope |
| Logo | Navy "PV" monogram with a compass star in a gold ring on cream. Shown at 52 px in the header; also used as the site icon |

The colors come from the logo. They are a little different from the approximate values in the [editorial brand guidelines](https://github.com/1leescott/practical-voyager-editorial/blob/main/docs/brand-guidelines.md), which were sampled earlier.

## Header and footer

Both are template parts, saved as block markup in [`custom/template-parts/`](../custom/template-parts/).

**Header** (`header.html`): logo and the site name as plain text on the left. Menu in the middle: Home, Blog (with a drop-down for Cruises, Casino Offers & Loyalty, Family Trips and Tips), Eats, Gear, Photos, Follow, About. On the right: a gold "Get updates" button, a compact search button, and small Facebook, Instagram and X icons. On a phone the menu collapses behind a menu icon.

**Footer** (`footer.html`): navy block with the site name and tagline, the same links plus Disclosure, "Follow TPV" buttons (Facebook, Instagram, X), the contact address, the affiliate note ("no affiliate links in the posts right now"), the responsible-gambling line with 1-800-MY-RESET, the trademark line, and a Privacy Policy link.

If the live header or footer ever breaks, paste the file back in the Site Editor (Appearance, Editor, Patterns, Template parts). Re-run the [health check](../scripts/site_check.py) afterwards.

## Pages

- **Home** is a static front page that uses the theme's "Page No Title" template: tagline, a short hello, "What's new on the blog" (the latest posts), and a small Eats photo strip.
- **Blog** lists every post, newest first, with topic links. It is an ordinary page, not the WordPress "posts page".
- **Eats, Gear, Photos, Follow TPV, Get updates**: simple pages. Eats, Gear and Get updates say "coming soon" until there is real content. No placeholder text meant for the author is ever left on a live page.

## Posts

- A post has a featured image (the cover). The theme shows it at a 3:2 shape with the sides trimmed, so a 16:9 image loses about 8% from each side. Keep the subject in the middle.
- The featured image is also the social-sharing image (Open Graph). When a new featured image does not show up as the sharing image, set the Open Graph image on the post in Yoast SEO.
- The byline reads "That TPV Guy". Author archive pages are switched off.
- Images inside a post are normal Image blocks, size Large, with alt text and, where useful, a caption.

## Image rules (short version)

The full rules are in the [editorial repo](https://github.com/1leescott/practical-voyager-editorial/blob/main/docs/image-rules.md). The ones that affect the site setup:

- Every photo uploaded to the Media Library has its location (GPS) and camera data removed first. Originals with location data are never left on the site.
- Explainer and how-to posts use a generic cover, never a real trip photo.
- An AI-generated or illustrated image is labeled as an illustration where it appears and never claims to show the author's actual room, ship or trip.
- Every image has descriptive alt text.
