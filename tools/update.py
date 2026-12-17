#!/usr/bin/env python3
"""Moves each package to its project's latest GitHub release.

  python3 tools/update.py            print what's out of date
  python3 tools/update.py --write    also update pkgver (and reset pkgrel to 1) in those PKGBUILDs

A PKGBUILD takes part by setting _repo=Owner/Name. Its releases are tagged v<version>, or
<_tagprefix><version> when it sets _tagprefix. Prints the names of the packages it changed, one per
line, on standard output; everything else goes to standard error. Set GITHUB_TOKEN to avoid the
API's low anonymous rate limit.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_RE = re.compile(r"^[0-9][0-9A-Za-z.]*$")   # what pacman allows in pkgver, minus - and :


def field(text: str, name: str) -> str | None:
    m = re.search(rf"^{name}=(['\"]?)([^'\"\n]*)\1\s*$", text, re.M)
    return m.group(2) if m else None


def api(path: str):
    req = urllib.request.Request(f"https://api.github.com/{path}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "rbi-packages"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def latest_tag(repo: str, prefix: str = "v") -> str | None:
    """The newest release tagged <prefix><version>. A project that also releases other things (VRChat
    packages, say) can have those as its "latest" release, so look further down the list if need be."""
    try:
        tag = api(f"repos/{repo}/releases/latest").get("tag_name")
        if tag and tag.startswith(prefix) and VERSION_RE.match(tag[len(prefix):]):
            return tag
        for rel in api(f"repos/{repo}/releases?per_page=50"):
            t = rel.get("tag_name") or ""
            if not rel.get("draft") and not rel.get("prerelease") and t.startswith(prefix) and VERSION_RE.match(t[len(prefix):]):
                return t
        return tag
    except Exception as e:  # a project with no release yet, or the API being down, shouldn't stop the others
        print(f"  {repo}: couldn't read the latest release ({e})", file=sys.stderr)
        return None


def split(v: str) -> list:
    """Splits a version the way vercmp does, near enough: runs of digits and of letters."""
    return [(0, int(p)) if p.isdigit() else (-1, p) for p in re.findall(r"\d+|[A-Za-z]+", v)]


def newer(a: str, b: str) -> bool:
    return split(a) > split(b)


def main() -> int:
    write = "--write" in sys.argv[1:]
    changed = []
    for pkgbuild in sorted(ROOT.glob("packages/*/PKGBUILD")):
        text = pkgbuild.read_text(encoding="utf-8")
        name, repo, current = pkgbuild.parent.name, field(text, "_repo"), field(text, "pkgver")
        if not repo or not current:
            print(f"  {name}: no _repo, versioned by hand ({current})", file=sys.stderr)
            continue
        prefix = field(text, "_tagprefix") or "v"
        tag = latest_tag(repo, prefix)
        if not tag:
            continue
        if not tag.startswith(prefix) or not VERSION_RE.match(tag[len(prefix):]):
            print(f"  {name}: the latest tag {tag!r} isn't {prefix}<version>; left at {current}", file=sys.stderr)
            continue
        latest = tag[len(prefix):]
        if not newer(latest, current):
            print(f"  {name}: {current} is the latest", file=sys.stderr)
            continue
        print(f"  {name}: {current} -> {latest}", file=sys.stderr)
        changed.append(name)
        if write:
            text = re.sub(r"^pkgver=.*$", f"pkgver={latest}", text, count=1, flags=re.M)
            text = re.sub(r"^pkgrel=.*$", "pkgrel=1", text, count=1, flags=re.M)
            pkgbuild.write_text(text, encoding="utf-8")
    for name in changed:
        print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
