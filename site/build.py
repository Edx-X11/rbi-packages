#!/usr/bin/env python3
"""
Builds packages.etworks.xyz: how to add the RBI repository to pacman, and what's in it.

  python3 site/build.py [--packages out/packages.json] [--out _site]

--packages is what tools/list-packages.py made from the published database. Without it the page
lists the PKGBUILDs in packages/ instead. Needs Python 3.10+ and the `markdown` package.
"""
import argparse
import datetime
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "Edx-X11/rbi-packages"
SITE_URL = "https://packages.etworks.xyz/"
SERVER = f"https://github.com/{REPO}/releases/download/repo"
ICONS = {"rbiplanede": "rbiplanede", "rb-term": "rb-term", "rb-files": "rb-files", "rbiscript-bin": "rbiscript", "rbi-bin": "rbi-archive",
         "gromfetch": "gromfetch", "edx-quill-bin": "edx-quill", "rbicrate-bin": "rbicrate", "edx-rose": "edx-rose",
         "rbi-kernel": "rbi-kernel", "rbi-desktop": "rbi-os", "daily-baa-bin": "daily-baa",
         "edx-live-weather": "edx-live-weather", "edx-screen-terminal-plus": "edx-screen-terminal-plus"}


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def code(text: str, lang: str = "shell") -> str:
    return f'<div class="code"><span class="code-lang">{esc(lang)}</span><pre><code>{esc(text)}</code></pre></div>'


def from_pkgbuilds() -> list:
    out = []
    for f in sorted(ROOT.glob("packages/*/PKGBUILD")):
        t = f.read_text(encoding="utf-8")
        get = lambda k: (re.search(rf"^{k}=(['\"]?)(.*?)\1\s*$", t, re.M) or [None, None, ""])[2]
        deps = re.search(r"^depends=\((.*?)\)", t, re.M | re.S)
        out.append({"name": get("pkgname"), "version": f"{get('pkgver')}-{get('pkgrel')}", "description": get("pkgdesc"),
                    "url": get("url"), "arch": re.sub(r"[()']", "", get("arch") or ""), "size": 0, "built": 0,
                    "depends": re.findall(r"'([^']+)'", deps.group(1)) if deps else [], "filename": ""})
    return out


def size(n: int) -> str:
    return f"{n / 1048576:.1f} MiB" if n >= 1048576 else f"{max(1, round(n / 1024))} KiB"


def card(p: dict, published: bool) -> str:
    icon = ICONS.get(p["name"])
    img = f'<img src="icons/{icon}.svg" width="48" height="48" alt="">' if icon else ""
    facts = [f'<span>{esc(p["version"])}</span>', f'<span>{esc(p["arch"])}</span>']
    if p.get("size"):
        facts.append(f'<span>{size(p["size"])}</span>')
    if p.get("built"):
        facts.append(f'<span>built {datetime.datetime.fromtimestamp(p["built"], datetime.UTC):%d %b %Y}</span>')
    links = [f'<a href="{esc(p["url"])}">Project</a>'] if p.get("url") else []
    links.append(f'<a href="https://github.com/{REPO}/blob/main/packages/{esc(p["name"])}/PKGBUILD">PKGBUILD</a>')
    if published and p.get("filename"):
        links.append(f'<a href="{SERVER}/{esc(p["filename"])}">Download</a>')
    deps = ", ".join(re.sub(r"[<>=].*", "", d) for d in p.get("depends", []))
    return f"""<article class="card pkg" id="{esc(p['name'])}">
  <header>{img}<div><h3>{esc(p['name'])}</h3><p class="facts">{''.join(facts)}</p></div></header>
  <p>{esc(p['description'])}</p>
  {f'<p class="small">Needs: {esc(deps)}</p>' if deps else ''}
  <p class="links">{' · '.join(links)}</p>
</article>"""


def page(packages: list, published: bool) -> str:
    conf = f"[rbi]\nSigLevel = Optional TrustAll\nServer = {SERVER}"
    cards = "".join(card(p, published) for p in packages)
    status = (f"{len(packages)} packages, published from the latest build." if published else
              "The first build hasn't published the repository yet; these are the recipes it will build.")
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": "RBI packages", "url": SITE_URL,
            "author": {"@type": "Person", "@id": "https://maddie.etworks.xyz/#me", "name": "Maddie/Matta"}}
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RBI packages: a pacman repository for Arch Linux and CachyOS</title>
<meta name="description" content="Add the RBI repository to pacman and install RBiPlaneDE, RB-Term, RBIScript, the RBI tools and apps, and the RBI Kernel on Arch Linux and CachyOS.">
<meta name="theme-color" content="#160c12" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#fbf4f5" media="(prefers-color-scheme: light)">
<script>try{{var t=localStorage.getItem('edx-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="canonical" href="{SITE_URL}">
<meta property="og:title" content="RBI packages">
<meta property="og:description" content="A pacman repository for everything RBI, built by GitHub Actions.">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:type" content="website">
<meta name="author" content="Maddie/Matta (E_DX)">
<link rel="icon" href="rbi-packages.svg" type="image/svg+xml">
<link rel="preload" href="fonts/SourceSans3.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="edx-load.css">
<script src="edx-load.js"></script>
<link rel="stylesheet" href="site.css">
<style>
.brand {{ display: inline-flex; align-items: center; gap: .5rem; }}
.pkgs {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 1rem; }}
.pkg header {{ display: flex; gap: .9rem; align-items: center; margin-bottom: .4rem; }}
.pkg h3 {{ margin: 0; font-family: var(--mono, monospace); font-size: 1.05rem; }}
.pkg .facts {{ margin: .15rem 0 0; display: flex; flex-wrap: wrap; gap: .35rem; }}
.pkg .facts span {{ font-size: .78rem; padding: .05rem .45rem; border-radius: 999px; background: var(--panel); border: 1px solid var(--border); color: var(--dim); }}
.pkg .links {{ margin-bottom: 0; }}
ol.steps li {{ margin-bottom: 1rem; }}
</style>
<script type="application/ld+json">{json.dumps(data)}</script>
</head>
<body>
<div class="edx-load follow-scheme" aria-hidden="true"><img src="rbi-packages.svg" width="112" height="112" alt=""><p>RBI packages<span>packages.etworks.xyz</span></p><b><i></i></b></div>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="./"><img src="rbi-packages.svg" width="26" height="26" alt=""> RBI packages</a>
  <nav aria-label="Site"><a href="#add" aria-current="page">Add it</a><a href="#packages">Packages</a><a href="#how">How it works</a><a href="https://github.com/{REPO}/wiki">Wiki</a><a href="https://github.com/{REPO}">GitHub</a></nav>
  <span></span>
  <button class="theme" type="button" aria-label="Switch between dark and light" title="Dark / light">◐</button>
</header>
<main id="main">
<section class="hero">
  <div class="hero-text">
    <p class="eyebrow">RBIndustries · RBI OS</p>
    <h1>Everything RBI, from pacman.</h1>
    <p class="lede">A package repository for Arch Linux and CachyOS: RBiPlaneDE, RB-Term, RB-Files, RBIScript, the RBI tools and
    apps, and the RBI Kernel. Built by GitHub Actions from each project's latest release, every day.</p>
    <div class="actions"><a class="btn" href="#add">Add it</a><a class="btn ghost" href="#packages">See the packages</a></div>
    <p class="small">{esc(status)}</p>
  </div>
  <div class="hero-code">{code("sudo pacman -Sy rbi-desktop")}</div>
</section>

<section id="add" aria-labelledby="add-h">
  <h2 id="add-h">Add it to pacman</h2>
  <ol class="steps">
    <li>Add these lines to the end of <code>/etc/pacman.conf</code> (<code>sudo nano /etc/pacman.conf</code>):
      {code(conf, "ini")}</li>
    <li>Refresh and install everything, or just what you want:
      {code("sudo pacman -Sy rbi-desktop\nsudo pacman -S rb-term rbiscript-bin")}</li>
    <li>From then on, <code>sudo pacman -Syu</code> keeps the RBI packages up to date with the rest of your system.</li>
  </ol>
  <p class="small"><strong>About SigLevel:</strong> the packages aren't signed with a key yet, so pacman is told to accept them
  without one. Each is built by GitHub Actions from the PKGBUILD linked on its card, from that project's own release.
  Once they're signed this page will give a key to trust instead.</p>
</section>

<section id="packages" aria-labelledby="packages-h">
  <h2 id="packages-h">Packages</h2>
  <div class="pkgs">{cards}</div>
</section>

<section id="how" class="band end" aria-labelledby="how-h">
  <h2 id="how-h">How it works</h2>
  <ul class="next">
    <li>Each package is a PKGBUILD in <a href="https://github.com/{REPO}/tree/main/packages">packages/</a>. The <code>-bin</code>
    ones repackage a project's released jar; the others build from the released source.</li>
    <li>Every day, <code>tools/update.py</code> moves each one to its project's latest GitHub release and fills in the checksums.</li>
    <li>Anything new is built with <code>makepkg</code> in a clean Arch Linux container (running its checks, such as RB-Term's
    tests), added to the database with <code>repo-add</code>, and uploaded to the
    <a href="https://github.com/{REPO}/releases/tag/repo">repo release</a>, which is the Server above.</li>
  </ul>
</section>
</main>
<footer class="foot">
  <p>Made by <a href="https://maddie.etworks.xyz/">Maddie/Matta (E_DX)</a> for RBIndustries · coloured with
  <a href="https://github.com/Edx-X11/E_DX-Rose">E_DX Rose</a> · part of <a href="https://etworks.xyz/">etworks.xyz</a> and
  <a href="https://os.etworks.xyz/">RBI OS</a></p>
  <p><a href="https://github.com/{REPO}">Source</a> · <a href="https://github.com/{REPO}/issues">Report a problem</a></p>
</footer>
<script src="site.js"></script>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--packages")
    ap.add_argument("--out", default="_site")
    args = ap.parse_args()
    packages, published = None, False
    if args.packages and Path(args.packages).is_file():
        try:
            packages = json.loads(Path(args.packages).read_text(encoding="utf-8"))
            published = bool(packages)
        except ValueError:
            packages = None
    if not packages:
        packages = from_pkgbuilds()
    order = ["rbi-desktop", "rbiplanede", "rb-term", "rb-files", "rbiscript-bin", "rbi-kernel"]
    packages.sort(key=lambda p: (order.index(p["name"]) if p["name"] in order else len(order), p["name"]))

    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "site" / "static", out)
    (out / "index.html").write_text(page(packages, published), encoding="utf-8")
    (out / "packages.json").write_text(json.dumps(packages, indent=1), encoding="utf-8")
    (out / "CNAME").write_text("packages.etworks.xyz\n", encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     f"  <url><loc>{SITE_URL}</loc></url>\n</urlset>\n", encoding="utf-8")
    print(f"Built {out}/index.html with {len(packages)} packages")


if __name__ == "__main__":
    main()
