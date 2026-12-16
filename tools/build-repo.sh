#!/bin/bash
# Builds the packages that aren't in the repository yet and publishes them, with the updated
# database, to the "repo" release. Runs as root in an archlinux container (see .github/workflows).
#
#   bash tools/build-repo.sh            build what's new and publish it
#   bash tools/build-repo.sh --all      rebuild every package
#   bash tools/build-repo.sh --local    build into out/ and stop: no download, no upload
#
# Needs GH_TOKEN (and GITHUB_REPOSITORY) to publish.
set -euo pipefail

REPO_NAME=rbi
TAG=repo
here="$(cd "$(dirname "$0")/.." && pwd)"
out="$here/out"
work=/tmp/rbi-build
all=false
local_only=false
for a in "$@"; do
  case "$a" in
    --all) all=true ;;
    --local) local_only=true ;;
    *) echo "unknown option $a" >&2; exit 2 ;;
  esac
done

mkdir -p "$out"
id builder >/dev/null 2>&1 || useradd -m builder
rm -rf "$work"
mkdir -p "$work"

# What's published already: name-version-release for each package in the current database.
have=""
if ! $local_only && gh release view "$TAG" --repo "$GITHUB_REPOSITORY" >/dev/null 2>&1; then
  gh release download "$TAG" --repo "$GITHUB_REPOSITORY" --dir "$out" --clobber \
    -p "$REPO_NAME.db.tar.gz" -p "$REPO_NAME.files.tar.gz" || true
  if [ -f "$out/$REPO_NAME.db.tar.gz" ]; then
    have="$(tar -tzf "$out/$REPO_NAME.db.tar.gz" | sed -n 's|^\([^/]*\)/$|\1|p')"
  fi
fi

built=()
for dir in "$here"/packages/*/; do
  name="$(basename "$dir")"
  cp -r "$dir" "$work/$name"
  chown -R builder "$work/$name"
  info="$(cd "$work/$name" && runuser -u builder -- makepkg --printsrcinfo)"
  ver="$(sed -n 's/^\tpkgver = //p' <<<"$info")"
  rel="$(sed -n 's/^\tpkgrel = //p' <<<"$info")"
  if ! $all && grep -qx "$name-$ver-$rel" <<<"$have"; then
    echo "== $name $ver-$rel is already in the repository"
    continue
  fi
  echo "== Building $name $ver-$rel"
  # Install what it needs from Arch's own repositories; our own packages (rbi-desktop's
  # dependencies) are only listed, never needed to build.
  needs="$(sed -n 's/^\t\(makedepends\|checkdepends\|depends\) = //p' <<<"$info" | sed 's/[<>=].*//' | sort -u)"
  official=()
  for n in $needs; do
    if pacman -Si "$n" >/dev/null 2>&1; then official+=("$n"); fi
  done
  if [ ${#official[@]} -gt 0 ]; then pacman -S --noconfirm --needed "${official[@]}" >/dev/null; fi
  (cd "$work/$name" && runuser -u builder -- makepkg --nodeps --force --noconfirm --cleanbuild)
  cp "$work/$name"/*.pkg.tar.zst "$out/"
  built+=("$name")
done

if [ ${#built[@]} -eq 0 ]; then
  echo "Nothing new to build."
  [ -f "$out/$REPO_NAME.db.tar.gz" ] && "$here/tools/list-packages.py" "$out/$REPO_NAME.db.tar.gz" > "$out/packages.json"
  exit 0
fi

cd "$out"
# shellcheck disable=SC2046
repo-add --new --remove "$REPO_NAME.db.tar.gz" $(ls -t ./*.pkg.tar.zst)
# GitHub release assets can't be links: replace repo-add's rbi.db -> rbi.db.tar.gz links with copies.
for f in "$REPO_NAME.db" "$REPO_NAME.files"; do
  rm -f "$f"
  cp "$f.tar.gz" "$f"
done
"$here/tools/list-packages.py" "$REPO_NAME.db.tar.gz" > packages.json
echo "Built: ${built[*]}"

$local_only && exit 0

if ! gh release view "$TAG" --repo "$GITHUB_REPOSITORY" >/dev/null 2>&1; then
  gh release create "$TAG" --repo "$GITHUB_REPOSITORY" --title "RBI package repository" --latest=false \
    --notes-file "$here/tools/release-notes.md"
fi
# New files first, then the database that points at them, so pacman never sees a database
# naming a file that isn't there yet.
gh release upload "$TAG" --repo "$GITHUB_REPOSITORY" --clobber ./*.pkg.tar.zst
gh release upload "$TAG" --repo "$GITHUB_REPOSITORY" --clobber \
  "$REPO_NAME.db" "$REPO_NAME.db.tar.gz" "$REPO_NAME.files" "$REPO_NAME.files.tar.gz" packages.json

# Remove package files the database no longer names (older versions).
keep="$(python3 -c 'import json,sys; print("\n".join(p["filename"] for p in json.load(open(sys.argv[1]))))' packages.json)"
gh api "repos/$GITHUB_REPOSITORY/releases/tags/$TAG" --jq '.assets[] | "\(.id) \(.name)"' |
while read -r id asset; do
  case "$asset" in
    *.pkg.tar.zst)
      if ! grep -qxF "$asset" <<<"$keep"; then
        echo "Removing the old $asset"
        gh api -X DELETE "repos/$GITHUB_REPOSITORY/releases/assets/$id"
      fi ;;
  esac
done
