# FAQ

**Does it work on CachyOS, EndeavourOS, Manjaro?**
CachyOS and EndeavourOS use Arch's packages, so yes. Manjaro holds Arch's packages back for a while,
so packages built against the newest Qt may need Manjaro to catch up first.

**Why GitHub Releases as the server?**
It's free, fast, served over HTTPS, and it keeps everything in one place with the PKGBUILDs. pacman
follows GitHub's download redirects without any setup.

**A package is behind its project's latest release.**
The daily build picks up new releases within a day. To get it now, run **Build the repository**
from the Actions tab.

**Can I use the AUR instead?**
Not yet: these packages are only here. Publishing the PKGBUILDs to the AUR as well is possible later.

**Where are the old versions?**
Only the newest version of each package is kept, as in Arch's own repositories.
