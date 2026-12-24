#!/usr/bin/env python3
"""Build the example site and the documented starter sites, and check the output.

  python3 scripts/check.py [--hugo hugo] [--base-url http://localhost:8099/]

1. Builds exampleSite into exampleSite/public. Any Hugo warning is a failure.
2. Builds a new site from each complete configuration in docs/installation*.md,
   so the setup readers copy keeps working.
3. In every build, each internal link, asset and #anchor must exist.

--base-url lets a local server show exampleSite/public afterwards, for the
layout check (see docs/styling.md).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
POST = """---
title: First post
date: 2026-01-01
categories: [Notes]
tags: [start]
authors: [Sam]
---

## A heading

Text with `code`.

```js
const a = 1;
```
"""


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "link" and values.get("rel") in ("preconnect", "dns-prefetch"):
            return
        for name in ("href", "src", "poster"):
            if values.get(name):
                self.links.append(values[name])
        for candidate in (values.get("srcset") or "").split(","):
            if candidate.strip():
                self.links.append(candidate.split()[0])


def build(hugo: str, site: Path, out: Path, base_url: str) -> bool:
    command = [hugo, "--source", str(site), "--destination", str(out), "--baseURL", base_url,
               "--cleanDestinationDir", "--panicOnWarning", "--printPathWarnings"]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        print(result.stdout + result.stderr, file=sys.stderr)
    return result.returncode == 0


def broken_links(out: Path, base_url: str) -> list[str]:
    pages: dict[Path, Page] = {}
    for path in sorted(out.rglob("*.html")):
        pages[path] = Page()
        pages[path].feed(path.read_text(encoding="utf-8"))
    host = urlsplit(base_url).netloc
    problems = []
    for path, page in pages.items():
        here = urljoin(base_url, path.relative_to(out).as_posix().removesuffix("index.html"))
        for link in page.links:
            url = urlsplit(urljoin(here, link))
            if url.scheme not in ("http", "https") or url.netloc != host:
                continue
            target = out / unquote(url.path).lstrip("/")
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                problems.append(f"{path.relative_to(out)}: {link} does not exist")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                problems.append(f"{path.relative_to(out)}: {link} has no such anchor")
    return problems


def starter_configs() -> list[tuple[str, str]]:
    found = []
    for doc in sorted((ROOT / "docs").glob("installation*.md")):
        blocks = re.findall(r"^```toml\n(.*?)^```", doc.read_text(encoding="utf-8"), re.M | re.S)
        complete = [b for b in blocks if "baseURL" in tomllib.loads(b)]
        found += [(f"{doc.name} configuration {i}", b) for i, b in enumerate(complete, 1)]
    return found


def starter_site(site: Path, config: str) -> list[str]:
    """Write a one-post site that uses config. Returns the pages it must publish."""
    (site / "themes").mkdir(parents=True)
    (site / "themes" / "hugo-gridline").symlink_to(ROOT, target_is_directory=True)
    (site / "hugo.toml").write_text(config, encoding="utf-8")
    settings = tomllib.loads(config)
    default = settings.get("defaultContentLanguage", "en")
    languages = settings.get("languages") or {default: {}}
    expected = []
    for code, language in languages.items():
        post = site / language.get("contentDir", "content") / "blog" / "first-post" / "index.md"
        post.parent.mkdir(parents=True)
        post.write_text(POST, encoding="utf-8")
        prefix = "" if code == default else f"{code}/"
        expected += [f"{prefix}index.html", f"{prefix}blog/first-post/index.html"]
    return expected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--hugo", default="hugo", help="Hugo executable")
    parser.add_argument("--base-url", default="https://example.org/", help="address the example site is built for")
    args = parser.parse_args()
    base_url = args.base_url.rstrip("/") + "/"
    failed = False

    def report(name: str, problems: list[str]) -> None:
        nonlocal failed
        failed = failed or bool(problems)
        print(f"{'FAIL' if problems else 'OK'}: {name}")
        for problem in problems:
            print(f"  - {problem}")

    out = ROOT / "exampleSite" / "public"
    built = build(args.hugo, ROOT / "exampleSite", out, base_url)
    report("example site", broken_links(out, base_url) if built else ["build failed"])

    configs = starter_configs()
    if not configs:
        report("docs/installation*.md", ["no complete configuration found"])
    for name, config in configs:
        with tempfile.TemporaryDirectory() as tmp:
            site, out = Path(tmp) / "site", Path(tmp) / "public"
            expected = starter_site(site, config)
            if not build(args.hugo, site, out, base_url):
                report(name, ["build failed"])
                continue
            missing = [f"{page} was not published" for page in expected if not (out / page).is_file()]
            report(name, missing + broken_links(out, base_url))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
