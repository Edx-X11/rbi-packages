# Packages

| Package | Installs | Commands |
|---|---|---|
| `rbi-desktop` | nothing itself: it depends on the rest (not `rbi-kernel`) | |
| `rbiplanede` | Global Themes, Plasma style, window frames, colours, icons, wallpapers, splash, SDDM and Plymouth themes, Konsole profiles | `rbiplane` |
| `rb-term` | the terminal, its desktop entry and icon | `rb-term` |
| `rb-files` | the file manager, its desktop entry and icon | `rb-files` |
| `rbiscript-bin` | `/usr/share/java/rbiscript/rbis.jar` | `rbis` |
| `rbi-bin` | `/usr/share/java/rbi/rbi.jar` and its icon | `rbi` |
| `gromfetch` | the fetch tool | `gromfetch` |
| `edx-quill-bin` | `/usr/share/java/edx-quill/edx-quill.jar`, desktop entry and icon | `edx-quill` |
| `rbicrate-bin` | `/usr/share/java/rbicrate/rbicrate.jar`, desktop entry, icon and the `.rbicrate` file type | `rbicrate` |
| `daily-baa-bin` | the Daily Baa app (desktop entry and icons) and its terminal edition | `daily-baa`, `daily-baa-terminal` |
| `edx-live-weather` | EDX Live Weather's terminal board | `edx-weather` |
| `edx-screen-terminal-plus` | the panel in `/usr/lib/edx-screen-terminal-plus`, run by Arch's `nodejs`; `edx-terminal@.service` for `/srv/<user>`. It leaves updating to pacman | `edx-terminal` |
| `edx-rose` | the palette and every port in `/usr/share/edx-rose`, and the KDE colour scheme | |
| `rbi-kernel` | `/usr/share/rbi-os/rbi-kernel.iso` | `rbi-kernel` |

`-bin` packages repackage a project's released jar or app; the others are built from the released source,
running the project's own tests in `check()`. Each package's PKGBUILD is in
[packages/](https://github.com/Edx-X11/rbi-packages/tree/main/packages), linked from its card on
[packages.etworks.xyz](https://packages.etworks.xyz/).

RB-Term looks for the RBI Kernel at `/usr/share/rbi-os/rbi-kernel.iso`, so with `rbi-kernel`
installed its **RBI Kernel (QEMU)** profile works with no settings.
