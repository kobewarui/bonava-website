"""Builds the site pages from src/. Run: python build.py

src/layout.html      shared head, header, menu and footer
src/band.html        "Have a tender..." strip, added to every page except contact
src/pages/*.html     one file per page: title/description/image lines, ---, then the content
"""
from pathlib import Path

root = Path(__file__).parent
layout = (root / "src/layout.html").read_text(encoding="utf8")
band = (root / "src/band.html").read_text(encoding="utf8")

for page in sorted((root / "src/pages").glob("*.html")):
    head, content = page.read_text(encoding="utf8").split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in head.splitlines())
    html = layout.replace("{{content}}", content)
    html = html.replace("{{band}}", "" if page.stem == "contact" else band)
    for key, value in meta.items():
        html = html.replace("{{" + key + "}}", value)
    # Mark the current page in the menu
    link = f'<a href="{page.name}">'
    nav, rest = html.split("</nav>", 1)
    html = nav.replace(link, link[:-1] + ' aria-current="page">') + "</nav>" + rest
    assert "{{" not in html, page.name
    (root / page.name).write_text(html, encoding="utf8", newline="\n")
    print("built", page.name)
