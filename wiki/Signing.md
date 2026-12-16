# Signing

pacman checks a signature on every package and database when `SigLevel` asks it to. The RBI
packages aren't signed yet, so the repository is added with `SigLevel = Optional TrustAll`: pacman
accepts them without a signature.

What protects you meanwhile: every package is built in a clean container by GitHub Actions from a
PKGBUILD you can read, with checksums of its sources committed here, and downloaded over HTTPS from
GitHub.

## Turning signing on

This needs a key that only the repository's owner holds:

1. Make a signing key: `gpg --full-generate-key` (ed25519, no expiry or a long one), named for RBI.
2. Export the private key (`gpg --armor --export-secret-keys KEYID`) and save it as a repository
   secret, `PACKAGER_GPG_KEY`, with its passphrase as `PACKAGER_GPG_PASSPHRASE`.
3. Publish the public key (`gpg --armor --export KEYID`) in this repository and on the site.

Then the workflow can sign with `makepkg --sign` and `repo-add --sign`, and the instructions become:

```sh
sudo pacman-key --recv-keys KEYID   # or --add the published key file
sudo pacman-key --lsign-key KEYID
```

```ini
[rbi]
SigLevel = Required DatabaseOptional
Server = https://github.com/Edx-X11/rbi-packages/releases/download/repo
```
