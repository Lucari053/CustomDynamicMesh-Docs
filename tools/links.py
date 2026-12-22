"""Checks every internal link of the built site, titles included. Run after: npm run build"""
import posixpath, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "docs" / ".vitepress" / "dist"
page = {p.relative_to(R).as_posix()[:-5]: p.read_text(encoding="utf-8") for p in R.rglob("*.html")}
ids = {k: set(re.findall(r'\bid="([^"]+)"', v)) for k, v in page.items()}
bad = 0
for k, v in page.items():
    for h in set(re.findall(r'<a[^>]*\bhref="([^"]+)"', v)):
        if re.match(r"https?:|mailto:", h): continue
        path, _, frag = h.partition("#")
        full = posixpath.normpath(posixpath.join("/" + posixpath.dirname(k), path)) if path else "/" + k
        q = (full + "/index" if path.endswith("/") else full).lstrip("/") or "index"
        if q not in page: print("no page ", k, "->", h); bad += 1
        elif frag and frag not in ids[q]: print("no title", k, "->", h); bad += 1
print(len(page), "pages,", bad, "broken links"); sys.exit(bool(bad))
