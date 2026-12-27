"""Export all standalone static pages and local assets, excluding all legacy media."""
from pathlib import Path
import shutil
from content import HOME, LAB, ABOUT_PAGE, STUDIES, catalog, detail, concepts, pillar_page, PILLARS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
TEMPLATE = (ROOT / "index.html").read_text(encoding="utf-8")
NAV = [("/", "Início"), ("/estudos/", "Projetos"), ("/conceitos/", "Cor, forma e movimento"), ("/laboratorio/", "Laboratório"), ("/sobre/", "Sobre")]
PAGES = [
    ("/", "Cor, forma e movimento", HOME),
    ("/estudos/", "Estudos de design", catalog()),
    ("/conceitos/", "Conceitos de design", concepts()),
    ("/laboratorio/", "Laboratório visual", LAB),
    ("/sobre/", "Sobre o projeto", ABOUT_PAGE),
]
for p in PILLARS:
    PAGES.append(("/conceitos/"+p[0]+"/",p[1],pillar_page(p)))
for idx, study in enumerate(STUDIES):
    PAGES.append(("/estudos/" + study["slug"] + "/", study["title"], detail(study, STUDIES[(idx + 1) % len(STUDIES)])))
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for route, title, body in PAGES:
    nav = []
    for href, label in NAV:
        selected = ' aria-current="page"' if route == href else ' aria-current="location"' if href in ("/estudos/", "/conceitos/") and route.startswith(href) else ""
        nav.append(f'<a href="{href}"{selected}>{label}</a>')
    path = OUT / route.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEMPLATE.replace("@@TITLE@@", title).replace("@@NAV@@", "".join(nav)).replace("@@BODY@@", body), encoding="utf-8")
for name in ("portfolio.css", "app.js", "LICENSE","favicon.png"):
    shutil.copy2(ROOT / name, OUT / name)
files = sorted(p for p in OUT.rglob("*") if p.is_file())
print(f"Built {len(files)} files ({sum(f.stat().st_size for f in files):,} bytes) in {OUT}")

