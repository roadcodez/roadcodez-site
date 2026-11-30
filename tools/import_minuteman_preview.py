#!/usr/bin/env python3
"""
Copy the Minuteman Kettle Corn static rebuild into site/minuteman/ as a client preview.

  python3 tools/import_minuteman_preview.py "/Users/Shared/Minuteman Popcorn/minuteman-site-proposed/site"

- Rewrites root-absolute href/src/data-full ("/x") to "/minuteman/x" (leaves "//host" alone).
- Adds <meta name="robots" content="noindex"> to every page so the preview never
  competes in search with the business's real site.
- Skips robots.txt and sitemap.xml (they describe the real domain).
"""
import re, shutil, sys
from pathlib import Path

PREFIX = "/minuteman"
ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "site" / "minuteman"
SKIP = {"robots.txt", "sitemap.xml", ".DS_Store"}
ATTR = re.compile(r'\b(href|src|data-full)="/(?!/)')
NOINDEX = '<meta name="robots" content="noindex">'

def main(src: Path):
    if not (src / "index.html").is_file():
        sys.exit(f"not a built site: {src}")
    if DEST.exists():
        shutil.rmtree(DEST)
    shutil.copytree(src, DEST, ignore=lambda d, names: [n for n in names if n in SKIP])
    pages = 0
    for p in DEST.rglob("*.html"):
        h = p.read_text(encoding="utf-8")
        h = ATTR.sub(lambda m: f'{m.group(1)}="{PREFIX}/', h)
        if NOINDEX not in h:
            h, n = re.subn(r"<head([^>]*)>", lambda m: f"<head{m.group(1)}>\n{NOINDEX}", h, count=1)
            if n != 1:
                sys.exit(f"no <head> in {p}")
        p.write_text(h, encoding="utf-8")
        pages += 1
    print(f"imported {pages} pages into {DEST.relative_to(ROOT)}")

if __name__ == "__main__":
    main(Path(sys.argv[1]))
