The RBI package repository for Arch Linux and CachyOS: RBiPlaneDE, RB-Term, RBIScript, the RBI tools and apps, and the RBI Kernel.

This release is the repository itself. Its files change whenever a package is updated, so don't download them by hand: add it to pacman.

```ini
# /etc/pacman.conf
[rbi]
SigLevel = Optional TrustAll
Server = https://github.com/Edx-X11/rbi-packages/releases/download/repo
```

```sh
sudo pacman -Sy rbi-desktop     # everything, or pick: rbiplanede rb-term rb-files rbiscript-bin rbi-bin gromfetch edx-quill-bin rbicrate-bin edx-rose rbi-kernel
```

The packages aren't signed yet, which is why SigLevel says Optional TrustAll; each one is built by GitHub Actions from the PKGBUILDs in this repository. See https://packages.etworks.xyz/ for the list.
