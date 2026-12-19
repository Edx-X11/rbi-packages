<p align="center"><img src="docs/rbi-packages-icon.png" alt="RBI packages icon" width="96"></p>

<h1 align="center">RBI packages</h1>

<p align="center">A pacman repository for Arch Linux and CachyOS with everything RBI: RBiPlaneDE, RB-Term, RB-Files, RBIScript, the RBI tools and apps, and the RBI Kernel.<br>
Built every day by GitHub Actions from each project's latest release, and tested by installing it on a fresh Arch. Themed with <a href="https://github.com/Edx-X11/E_DX-Rose">E_DX Rose</a>.</p>

<p align="center">
<a href="https://github.com/Edx-X11/rbi-packages/releases/tag/repo"><img alt="Repository" src="https://img.shields.io/badge/repo-%5Brbi%5D-e7a3ad?style=for-the-badge&labelColor=160c12"></a>
<a href="https://github.com/Edx-X11/rbi-packages/actions/workflows/build.yml"><img alt="Build" src="https://img.shields.io/github/actions/workflow/status/Edx-X11/rbi-packages/build.yml?branch=main&style=for-the-badge&labelColor=160c12&color=8fd6a5&label=build"></a>
<a href="https://packages.etworks.xyz/"><img alt="Website" src="https://img.shields.io/badge/website-packages.etworks.xyz-e7a3ad?style=for-the-badge&labelColor=160c12"></a>
<a href="https://github.com/Edx-X11/rbi-packages/wiki"><img alt="Wiki" src="https://img.shields.io/badge/wiki-read%20me-f3c1c9?style=for-the-badge&labelColor=160c12"></a>
<a href="LICENSE"><img alt="Licence" src="https://img.shields.io/badge/licence-MIT-b9a0f0?style=for-the-badge&labelColor=160c12"></a>
</p>

<p align="center"><b><a href="https://packages.etworks.xyz/">packages.etworks.xyz</a></b>: every package, its version and what it needs.</p>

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
sudo pacman -S rb-term rb-files rbiscript-bin
```

`sudo pacman -Syu` keeps them up to date with the rest of your system. The packages aren't signed with a key yet, which is why `SigLevel` accepts them without one; each is built from the PKGBUILD here, in a clean container, from that project's own release. [E_DX's Arch install script](https://github.com/Edx-X11/E_DX-s-Arch-install-Script) adds the repo for you.

## What's in it

| Package | What it is | Built from |
|---|---|---|
| `rbi-desktop` | all of the below (the kernel image is optional) | this repository |
| `rbiplanede` | rose glass for KDE Plasma 6: themes, window frames, icons, wallpapers, login and boot screens | [RBiPlaneDE](https://github.com/Edx-X11/RBiPlaneDE) |
| `rb-term` | the terminal for Linux, Windows and the RBI Kernel | [RB-Term](https://github.com/Edx-X11/-RB-Term), from source, tests run |
| `rb-files` | the file manager that checks `.rbicrate` archives | [RB-Files](https://github.com/Edx-X11/RB-Files), from source, tests run |
| `rbiscript-bin` | RBIScript and `rbis` | [RBIScript](https://github.com/Edx-X11/RBIScript), the released jar |
| `rbi-bin` | the RBIndustries Archive, `rbi` | [rbi](https://github.com/Edx-X11/rbi), the released jar |
| `gromfetch` | system info at a glance, in C | [Gromfetch](https://github.com/Edx-X11/Gromfetch), from source, tests run |
| `edx-quill-bin` | EDX Quill, the document editor | [EDX-Quill](https://github.com/Edx-X11/EDX-Quill), the released jar |
| `rbicrate-bin` | RBI Crate, for `.rbicrate` archives | [rbicrate](https://github.com/Edx-X11/rbicrate), the released jar |
| `daily-baa-bin` | Daily Baa, the daily sheep puzzle: the app and `daily-baa-terminal` | [Daily-Baa](https://github.com/Edx-X11/Daily-Baa), the released app |
| `edx-live-weather` | EDX Live Weather's board in the terminal, `edx-weather` | [E_DX-s-weather-script](https://github.com/Edx-X11/E_DX-s-weather-script), the released script |
| `edx-screen-terminal-plus` | the Minecraft server panel, `edx-terminal`, with a systemd service | [EDX-Screen-Terminal-Plus](https://github.com/Edx-X11/EDX-Screen-Terminal-Plus), the released panel |
| `edx-rose` | the E_DX Rose palette and its themes, in `/usr/share/edx-rose` | [E_DX-Rose](https://github.com/Edx-X11/E_DX-Rose) |
| `rbi-os-settings` | RBI OS's defaults: RBiPlaneDE switched on at each person's first login, and the RBiPlane login screen. The RBI OS installer adds it; you don't need it on another Arch or CachyOS system | this repository |
| `rbi-kernel` | the RBI Kernel ISO in `/usr/share/rbi-os`, and `rbi-kernel` to boot it in QEMU | [RBI-OS-](https://github.com/Edx-X11/RBI-OS-) |

## How it works

```text
every day, and on every push
 └─► tools/update.py       move each PKGBUILD to its project's latest GitHub release
      └─► updpkgsums       fill in the checksums, commit them here
           └─► makepkg     build what's new in a clean Arch container, running each package's tests
                └─► repo-add + upload to the "repo" release, which is pacman's Server
                     └─► a fresh Arch adds [rbi], installs everything and uses it, booting the RBI Kernel too
```

The [wiki](https://github.com/Edx-X11/rbi-packages/wiki) explains each step, how to [add a package](https://github.com/Edx-X11/rbi-packages/wiki/Adding-a-Package), and what's needed to [sign the packages](https://github.com/Edx-X11/rbi-packages/wiki/Signing).

## Part of RBI OS

This is the `rbi` repository [RBI OS](https://github.com/Edx-X11/RBI-OS-) installs and updates from. It works on any Arch-based system today.

## Licence

MIT, for the PKGBUILDs, tools and site. Each package keeps its own project's licence. Made by [Maddie/Matta (E_DX)](https://maddie.etworks.xyz/) for RBIndustries.
