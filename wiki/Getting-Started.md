# Getting Started

## Add the repository

Open pacman's settings as root (`sudo nano /etc/pacman.conf`) and add this at the end, after the
official repositories:

```ini
[rbi]
SigLevel = Optional TrustAll
Server = https://github.com/Edx-X11/rbi-packages/releases/download/repo
```

Then refresh:

```sh
sudo pacman -Sy
pacman -Sl rbi        # lists what's in it
```

## Install

Everything at once:

```sh
sudo pacman -S rbi-desktop
```

`rbi-desktop` brings RBiPlaneDE, RB-Term, RB-Files, RBIScript, the RBI Archive, gromfetch, EDX Quill,
RBI Crate and E_DX Rose. The RBI Kernel image is separate: `sudo pacman -S rbi-kernel`.

Or pick what you want, for example `sudo pacman -S rb-term rbiscript-bin`.

The Java apps (`rbiscript-bin`, `rbi-bin`, `edx-quill-bin`, `rbicrate-bin`) need Java 21 or newer.
If pacman asks which Java to install, `jre-openjdk` is a good choice.

## Afterwards

- `sudo pacman -Syu` updates the RBI packages with everything else.
- RBiPlaneDE is installed but not switched on: run `rbiplane apply auto` (or choose it in System
  Settings > Colours & Themes).
- `rbi-kernel` boots the RBI Kernel in QEMU, with its console in your terminal (needs `qemu-system-x86`).

## Removing it

`sudo pacman -Rns rbi-desktop` and whichever packages you added, then delete the `[rbi]` lines from
`/etc/pacman.conf` and run `sudo pacman -Sy`.
