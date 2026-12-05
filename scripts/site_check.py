#!/usr/bin/env python3
"""Quick health check for a WordPress site (standard library only, GET/HEAD requests only).

Checks that the home page, the sitemap index, robots.txt and every published
post/page URL (from the public REST API) answer with HTTP 200. Optionally checks
that plain http:// redirects to https:// (``--check-http``).

Usage:
    python scripts/site_check.py --site https://thepracticalvoyager.com [--check-http]
Exit code is 0 when every check passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request

UA = "practical-voyager-check/1.0 (+https://thepracticalvoyager.com)"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):  # noqa: D401 - stdlib hook
        return None


def status(url: str, follow: bool = True) -> tuple[int, str]:
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(_NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with opener.open(req, timeout=30) as resp:
            return resp.status, resp.headers.get("Location", "")
    except urllib.error.HTTPError as err:
        return err.code, err.headers.get("Location", "")
    except urllib.error.URLError as err:
        return 0, str(err.reason)


def published_urls(site: str) -> list[str]:
    urls: list[str] = []
    for route in ("posts", "pages"):
        api = f"{site}/wp-json/wp/v2/{route}?per_page=100&_fields=link"
        req = urllib.request.Request(api, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as resp:
            urls += [item["link"] for item in json.load(resp)]
    return urls


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default="https://thepracticalvoyager.com")
    ap.add_argument("--check-http", action="store_true", help="also check http:// redirects to https://")
    args = ap.parse_args()
    site = args.site.rstrip("/")

    targets = [f"{site}/", f"{site}/sitemap_index.xml", f"{site}/robots.txt"] + published_urls(site)
    failures = 0
    for url in targets:
        code, _ = status(url)
        ok = code == 200
        failures += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {code} {url}")

    if args.check_http and site.startswith("https://"):
        http_url = "http://" + site[len("https://"):] + "/"
        code, location = status(http_url, follow=False)
        ok = code in (301, 302, 307, 308) and location.startswith("https://")
        failures += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {code} {http_url} -> {location or '(no redirect)'}")

    print(f"{failures} problem(s)" if failures else "all checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
