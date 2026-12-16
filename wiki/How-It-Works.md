# How It Works

Everything runs in `.github/workflows/build.yml`: every day at 03:41 UTC, on every push to `main`,
and by hand from the Actions tab.

## 1. Follow the releases

`tools/update.py --write` reads each `packages/*/PKGBUILD`. One that sets `_repo=Owner/Name` follows
that project: it asks GitHub for the latest release, and if its tag (`v<version>`, or
`<_tagprefix><version>`) is newer than `pkgver`, it moves `pkgver` there and resets `pkgrel` to 1.

## 2. Checksums

For every package that changed, or still says `'SKIP'`, `updpkgsums` downloads the sources and
writes their SHA-256s into the PKGBUILD. The workflow commits that to `main`, so the repository
always shows exactly what was built.

## 3. Build what's new

`tools/build-repo.sh` downloads the published database (`rbi.db.tar.gz`) and builds only packages
whose `name-version-release` isn't in it yet (or all of them, when run by hand with **Rebuild every
package**). Each is built by `makepkg` as an ordinary user in a fresh `archlinux` container, with
its `check()` run, so RB-Term, RB-Files and gromfetch are tested again before they're published.

## 4. Publish

`repo-add` adds the new packages to the database. The package files go up to the
[`repo` release](https://github.com/Edx-X11/rbi-packages/releases/tag/repo) first, then the
database that names them, so pacman never sees a database pointing at a file that isn't there yet.
Package files for replaced versions are deleted. `tools/list-packages.py` turns the database into
`packages.json`.

## 5. Try it like a user

A second, fresh Arch container adds `[rbi]` the way [[Getting Started]] says, installs
`rbi-desktop` and `rbi-kernel`, and uses them: `gromfetch`, `rbis version`, `rbiplane version`,
`rb-files --version`, RB-Term's profile list, the desktop entries and colour scheme, and finally
the RBI Kernel booted from its package in QEMU until it reaches the `rbi>` prompt.

## 6. The site

`site/build.py` makes [packages.etworks.xyz](https://packages.etworks.xyz/) from `packages.json`.
