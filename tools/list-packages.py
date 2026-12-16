#!/usr/bin/env python3
"""Prints the packages in a pacman database (rbi.db.tar.gz) as JSON, for the website and for
build-repo.sh to know which package files to keep.

  python3 tools/list-packages.py out/rbi.db.tar.gz > packages.json
"""
import json
import sys
import tarfile


def parse_desc(text: str) -> dict:
    fields, key = {}, None
    for line in text.splitlines():
        if line.startswith("%") and line.endswith("%"):
            key = line.strip("%").lower()
            fields[key] = []
        elif line and key:
            fields[key].append(line)
    return fields


def main() -> None:
    out = []
    with tarfile.open(sys.argv[1]) as tar:
        for member in tar.getmembers():
            if not member.name.endswith("/desc"):
                continue
            d = parse_desc(tar.extractfile(member).read().decode("utf-8"))
            one = lambda k: (d.get(k) or [""])[0]
            out.append({
                "name": one("name"), "version": one("version"), "description": one("desc"),
                "filename": one("filename"), "url": one("url"), "arch": one("arch"),
                "size": int(one("csize") or 0), "installed_size": int(one("isize") or 0),
                "built": int(one("builddate") or 0), "depends": d.get("depends", []),
                "optdepends": d.get("optdepends", []), "licenses": d.get("license", []),
                "sha256": one("sha256sum"),
            })
    out.sort(key=lambda p: p["name"])
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
