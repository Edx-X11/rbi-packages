# RBI packages

A pacman repository for **Arch Linux** and **CachyOS** with everything RBI: RBiPlaneDE, RB-Term,
RBIScript, the RBI tools and apps, and the RBI Kernel. GitHub Actions builds it from each project's
latest release, every day. **[packages.etworks.xyz](https://packages.etworks.xyz/)** lists what's in it.

## Add it

Add this to the end of `/etc/pacman.conf`:

```ini
[rbi]
SigLevel = Optional TrustAll
Server = https://github.com/Edx-X11/rbi-packages/releases/download/repo
```

Then install everything, or pick:

```sh
sudo pacman -Sy rbi-desktop
sudo pacman -S rb-term rbiscript-bin
```

`sudo pacman -Syu` keeps them up to date. The packages aren't signed with a key yet, which is why
`SigLevel` accepts them without one; each is built from the PKGBUILD here, in a clean container,
from that project's own release.

## What's in it

| Package | What it is | From |
| --- | --- | --- |
| `rbi-desktop` | all of the below (the kernel image is optional) | this repository |
| `rbiplanede` | rose glass for KDE Plasma 6: themes, window frames, icons, wallpapers, login and boot screens | [RBiPlaneDE](https://github.com/Edx-X11/RBiPlaneDE), source |
| `rb-term` | the terminal for Linux, Windows and the RBI Kernel | [RB-Term](https://github.com/Edx-X11/-RB-Term), built from source, tests run |
| `rb-files` | the file manager, which checks `.rbicrate` archives | [RB-Files](https://github.com/Edx-X11/RB-Files), built from source, tests run |
| `rbiscript-bin` | RBIScript and `rbis` | [RBIScript](https://github.com/Edx-X11/RBIScript), the released jar |
| `rbi-bin` | the RBIndustries Archive, `rbi` | [rbi](https://github.com/Edx-X11/rbi), the released jar |
| `gromfetch` | system info fetch, in C | [Gromfetch](https://github.com/Edx-X11/Gromfetch), built from source |
| `edx-quill-bin` | EDX Quill, the document editor | [EDX-Quill](https://github.com/Edx-X11/EDX-Quill), the released jar |
| `rbicrate-bin` | RBI Crate, for `.rbicrate` archives | [rbicrate](https://github.com/Edx-X11/rbicrate), the released jar |
| `edx-rose` | the E_DX Rose palette and its themes, in `/usr/share/edx-rose` | [E_DX-Rose](https://github.com/Edx-X11/E_DX-Rose) |
| `rbi-kernel` | the RBI Kernel ISO in `/usr/share/rbi-os`, and `rbi-kernel` to boot it in QEMU | [RBI-OS-](https://github.com/Edx-X11/RBI-OS-) |

## How it works

- `packages/<name>/PKGBUILD` is each package's recipe. A PKGBUILD with `_repo=Owner/Name` follows
  that project's releases (tagged `v<version>`, or `<_tagprefix><version>`).
- `tools/update.py --write` moves each one to its project's latest release; `updpkgsums` fills in
  the checksums, and the workflow commits that here.
- `tools/build-repo.sh` reads the published database, builds only what isn't in it yet with
  `makepkg` (as an ordinary user, running each package's `check()`), adds them with `repo-add`, and
  uploads the packages and database to the [`repo` release](https://github.com/Edx-X11/rbi-packages/releases/tag/repo),
  removing files for versions that were replaced.
- `tools/list-packages.py` turns the database into `packages.json`, which `site/build.py` makes
  into packages.etworks.xyz.

All of it runs in `.github/workflows/build.yml`, daily and on every push. Run it by hand from the
Actions tab, with **Rebuild every package** to start from scratch.

### Adding a package

1. Make `packages/<name>/PKGBUILD`, with `_repo=Edx-X11/<repo>` if it follows a project's
   releases, and `sha256sums=('SKIP')` (the workflow fills them in).
2. Try it in Arch: `cd packages/<name> && updpkgsums && makepkg -si`.
3. Push. Add it to `rbi-desktop`'s `depends` if it belongs in everyone's install.

MIT licensed. Made by [Maddie/Matta (E_DX)](https://maddie.etworks.xyz/) for RBIndustries.
