#!/usr/bin/env python3
"""Fail the build if the static site has broken internal links, dangling
in-page anchors, bare '#' placeholders, or unbalanced HTML tags.

Usage: python3 scripts/check_site.py
Exit code 0 = ok, 1 = problems found.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_FILES = sorted(ROOT.glob("*.html"))

SKIP_PREFIXES = ("http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:")


class SiteParser(HTMLParser):
    VOID = {
        "area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr",
    }

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            value = attrs.get(name)
            if value:
                self.links.append(value)
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append(f"unmatched </{tag}> (open: {self.stack[-3:]})")


def check_file(path: Path):
    errors = []
    parser = SiteParser()
    parser.feed(path.read_text(encoding="utf-8"))
    errors.extend(parser.errors)
    if parser.stack:
        errors.append(f"unclosed tags: {parser.stack}")

    for target in parser.links:
        if target.startswith(SKIP_PREFIXES):
            continue
        if target.startswith("/"):
            # site-root absolute path (e.g. the 404 home link); not verifiable locally
            continue
        if target == "#":
            errors.append(f"bare '#' link (placeholder) in {path.name}")
            continue
        if target.startswith("#"):
            anchor = target[1:]
            if anchor and anchor not in parser.ids:
                errors.append(f"in-page anchor '#{anchor}' has no matching id in {path.name}")
            continue
        path_part = target.split("#")[0].split("?")[0]
        if not path_part:
            continue
        resolved = (path.parent / path_part).resolve()
        if resolved.is_dir():
            resolved = resolved / "index.html"
        if not resolved.exists():
            errors.append(f"missing local target '{target}' in {path.name}")
    return errors


def main() -> int:
    if not HTML_FILES:
        print("Site check: no HTML files found.")
        return 0
    problems = []
    for path in HTML_FILES:
        problems.extend(check_file(path))
    if problems:
        print("Site check FAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"Site check passed: {len(HTML_FILES)} HTML files, links/anchors/tags OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())