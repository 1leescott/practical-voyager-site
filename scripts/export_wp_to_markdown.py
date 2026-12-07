#!/usr/bin/env python3
"""Export published posts and pages from a WordPress site to Markdown files.

Uses only the Python standard library and the *public* WordPress REST API
(``/wp-json/wp/v2/posts`` and ``/wp-json/wp/v2/pages``). No login is needed
and nothing on the site is ever modified: every request is a plain GET.

Each item becomes ``<out>/posts/<slug>.md`` or ``<out>/pages/<slug>.md`` with
YAML front matter (title, slug, type, url, date, modified, description) followed
by the body converted from HTML to Markdown.

Usage:
    python scripts/export_wp_to_markdown.py \
        --site https://thepracticalvoyager.com --out ../practical-voyager-content/content
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

USER_AGENT = "practical-voyager-export/1.0 (+https://thepracticalvoyager.com)"
BLOCK_TAGS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "blockquote", "hr", "figure", "div", "table"}


_STRIPPED = object()  # marker on the href stack for links that are written as plain text


class _Converter(HTMLParser):
    """Small HTML -> Markdown converter covering what WordPress core blocks emit."""

    def __init__(self, strip_links: Iterable[str] = ()) -> None:
        super().__init__(convert_charrefs=True)
        self.strip_links = tuple(strip_links)
        self.out: list[str] = []
        self.list_stack: list[dict] = []
        self.href_stack: list[str | None] = []
        self.quote_depth = 0
        self.in_pre = False

    # -- helpers ---------------------------------------------------------
    def _w(self, text: str) -> None:
        self.out.append(text)

    def _para_break(self) -> None:
        joined = "".join(self.out)
        if joined and not joined.endswith("\n\n"):
            self._w("\n\n" if not joined.endswith("\n") else "\n")

    # -- parser callbacks --------------------------------------------------
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._para_break()
            self._w("#" * int(tag[1]) + " ")
        elif tag == "p":
            self._para_break()
            if self.quote_depth:
                self._w("> " * self.quote_depth)
        elif tag in {"strong", "b"}:
            self._w("**")
        elif tag in {"em", "i"}:
            self._w("*")
        elif tag == "a":
            href = a.get("href")
            if href and any(part in href for part in self.strip_links):
                # Keep the link text but drop the link (used for links to private people's accounts).
                self.href_stack.append(_STRIPPED)
            else:
                self.href_stack.append(href)
                self._w("[")
        elif tag in {"ul", "ol"}:
            if not self.list_stack:
                self._para_break()
            self.list_stack.append({"type": tag, "n": 0})
        elif tag == "li":
            if "".join(self.out) and not "".join(self.out).endswith("\n"):
                self._w("\n")
            depth = max(len(self.list_stack) - 1, 0)
            item = self.list_stack[-1] if self.list_stack else {"type": "ul", "n": 0}
            item["n"] += 1
            marker = f"{item['n']}." if item["type"] == "ol" else "-"
            self._w("  " * depth + marker + " ")
        elif tag == "br":
            self._w("  \n")
        elif tag == "blockquote":
            self._para_break()
            self.quote_depth += 1
        elif tag == "hr":
            self._para_break()
            self._w("---\n\n")
        elif tag == "figure":
            self._para_break()
        elif tag == "figcaption":
            # The caption goes on its own line under the image, in italics.
            self._para_break()
            self._w("*")
        elif tag == "img":
            self._w(f"![{a.get('alt') or ''}]({a.get('src') or ''})")
        elif tag == "code" and not self.in_pre:
            self._w("`")
        elif tag == "pre":
            self._para_break()
            self._w("```\n")
            self.in_pre = True

    def handle_endtag(self, tag: str) -> None:
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6", "p"}:
            self._w("\n\n")
        elif tag in {"strong", "b"}:
            self._w("**")
        elif tag in {"em", "i"}:
            self._w("*")
        elif tag == "a":
            href = self.href_stack.pop() if self.href_stack else None
            if href is _STRIPPED:
                return
            self._w(f"]({href})" if href else "]")
        elif tag in {"ul", "ol"}:
            if self.list_stack:
                self.list_stack.pop()
            if not self.list_stack:
                self._w("\n\n")
        elif tag == "li":
            self._w("\n")
        elif tag == "blockquote":
            self.quote_depth = max(self.quote_depth - 1, 0)
            self._w("\n\n")
        elif tag == "figcaption":
            self._w("*\n\n")
        elif tag == "figure":
            self._para_break()
        elif tag == "code" and not self.in_pre:
            self._w("`")
        elif tag == "pre":
            self.in_pre = False
            self._w("\n```\n\n")

    def handle_data(self, data: str) -> None:
        if self.in_pre:
            self._w(data)
            return
        data = re.sub(r"\s+", " ", data)
        if not data.strip() and (not self.out or self.out[-1].endswith("\n")):
            return
        self._w(data)


def html_to_markdown(source: str, strip_links: Iterable[str] = ()) -> str:
    """Convert a WordPress HTML fragment to tidy Markdown.

    ``strip_links`` is a list of substrings; any link whose address contains one of them is
    written as plain text instead of a link.
    """
    parser = _Converter(strip_links)
    parser.feed(source)
    parser.close()
    text = "".join(parser.out)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def plain_text(rendered: str) -> str:
    """Strip tags and decode entities (used for titles and descriptions)."""
    return html.unescape(re.sub(r"<[^>]+>", "", rendered)).strip()


def yaml_quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)  # JSON strings are valid YAML


def front_matter(item: dict, kind: str) -> str:
    yoast = item.get("yoast_head_json") or {}
    fields = [
        ("title", plain_text(item["title"]["rendered"])),
        ("slug", item["slug"]),
        ("type", kind),
        ("url", item["link"]),
        ("date", item["date"]),
        ("modified", item["modified"]),
    ]
    desc = yoast.get("description") or plain_text(item.get("excerpt", {}).get("rendered", ""))
    if desc:
        fields.append(("description", desc))
    if yoast.get("title"):
        fields.append(("seo_title", yoast["title"]))
    lines = ["---"] + [f"{k}: {yaml_quote(v)}" for k, v in fields] + ["---", ""]
    return "\n".join(lines)


def fetch_json(url: str) -> tuple[list[dict], int]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        total_pages = int(resp.headers.get("X-WP-TotalPages", "1"))
        return json.load(resp), total_pages


def fetch_all(site: str, route: str) -> Iterable[dict]:
    page = 1
    while True:
        url = f"{site.rstrip('/')}/wp-json/wp/v2/{route}?per_page=100&page={page}&status=publish"
        try:
            items, total_pages = fetch_json(url)
        except urllib.error.HTTPError as err:
            if err.code == 400 and page > 1:  # past the last page
                return
            raise
        yield from items
        if page >= total_pages:
            return
        page += 1


def export(site: str, out: Path, strip_links: Iterable[str] = ()) -> list[Path]:
    written: list[Path] = []
    for route, kind in (("posts", "post"), ("pages", "page")):
        folder = out / route
        folder.mkdir(parents=True, exist_ok=True)
        for item in fetch_all(site, route):
            body = html_to_markdown(item["content"]["rendered"], strip_links)
            path = folder / f"{item['slug']}.md"
            path.write_text(front_matter(item, kind) + "\n" + body, encoding="utf-8")
            written.append(path)
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default="https://thepracticalvoyager.com", help="site base URL")
    ap.add_argument("--out", default="content", help="output folder (posts/ and pages/ are created inside)")
    ap.add_argument(
        "--strip-link",
        action="append",
        default=[],
        metavar="TEXT",
        help="write links whose address contains TEXT as plain text (repeatable); "
        "use it for links to private people's social accounts",
    )
    args = ap.parse_args(argv)
    try:
        written = export(args.site, Path(args.out), args.strip_link)
    except (urllib.error.URLError, OSError, KeyError, ValueError) as err:
        print(f"export failed: {err}", file=sys.stderr)
        return 1
    for path in written:
        print(f"wrote {path}")
    print(f"{len(written)} files exported")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
