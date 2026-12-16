# Adding a Package

1. Make `packages/<name>/PKGBUILD`. If it follows a project's GitHub releases, set
   `_repo=Edx-X11/<repo>` (and `_tagprefix=` if its tags aren't `v<version>`), and use `$_repo` and
   `$pkgver` in `source=`.
2. Use `sha256sums=('SKIP')`: the workflow fills in the real ones and commits them.
3. Name downloaded sources with the version (`"$pkgname-$pkgver.tar.gz::https://…"`), so a new
   version never reuses an old cached file.
4. Add `options=('!debug')` for compiled packages, so no `-debug` package is made.
5. Try it in Arch: `cd packages/<name> && updpkgsums && makepkg -si`.
6. Push. If it belongs in everyone's install, add it to `rbi-desktop`'s `depends` and bump that
   package's `pkgrel`.
7. Add its icon to `site/static/icons/` and its name to `ICONS` in `site/build.py`.

Package names follow Arch's habits: `-bin` for repackaged builds, the project's own name for
packages built from source.
