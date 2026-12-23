#!/usr/bin/env python3
"""Make the pages of the website from `pages/`.

Each page is the layout with its own title, description and body. Each local asset URL gets ?v=<content hash>, so
browsers load a changed file fresh. With --check, the script changes nothing and fails when a page is old.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAV = [
    ("android", "Android apps"),
    ("launcher", "Launcher"),
    ("firewall", "Firewall"),
    ("ssh", "SSH"),
    ("developers", "Developers"),
    ("addons", "Add-ons"),
]
ASSET = re.compile(r"(assets/[\w./-]+\.\w+|(?<=\")style\.css)(?:\?v=[0-9a-f]+)?")
PICTURE = re.compile(r'<tv-picture name="([\w-]+)" alt="([^"]+)"(?: caption="([^"]+)")?( first)?>')


def stamp(text):
    def add(match):
        path = ROOT / match[1]
        if not path.is_file():
            sys.exit(f"missing asset: {match[1]}")
        return f"{match[1]}?v={hashlib.sha256(path.read_bytes()).hexdigest()[:8]}"

    return ASSET.sub(add, text)


def picture(match):
    name, alt, caption, first = match.groups()
    load = 'fetchpriority="high"' if first else 'loading="lazy"'
    text = f"<figcaption>{caption}</figcaption>" if caption else ""
    src = f"assets/tv/{name}-1600.webp"
    sources = (f'srcset="assets/tv/{name}-800.webp 800w, {src} 1600w" '
               'sizes="(min-width: 961px) 50vw, 94vw" ')
    return (
        f'<figure class="tv"><img src="{src}" {sources}'
        f'width="1600" height="900" {load} alt="{alt}">{text}</figure>'
    )


def render(template, values):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], template)


def page(source, layout):
    head, body = source.read_text().split("\n---\n", 1)
    values = dict(line.split(": ", 1) for line in head.splitlines())
    name = source.stem
    if "heading" in values:
        intro = (ROOT / "pages/intro.inc").read_text()
        body = render(intro, values) + body
    current = ' aria-current="page"'
    links = "\n".join(
        f'      <li><a href="{target}.html"{current if target == name else ""}>{label}</a></li>'
        for target, label in NAV
    )
    values |= {
        "url": "" if name == "index" else f"{name}.html",
        "home": ' aria-current="page"' if name == "index" else "",
        "nav": links,
        "body": PICTURE.sub(picture, body.strip()),
    }
    return stamp(render(layout, values))


def main():
    check = "--check" in sys.argv[1:]
    style = ROOT / "style.css"
    layout = (ROOT / "pages/layout.html").read_text()
    # The stylesheet comes first, because its own hash includes the hashes of the fonts.
    jobs = [(style, lambda: stamp(style.read_text()))]
    for source in sorted((ROOT / "pages").glob("*.html")):
        if source.name != "layout.html":
            jobs.append((ROOT / source.name, lambda source=source: page(source, layout)))
    old = []
    for target, make in jobs:
        text = make()
        if not target.is_file() or target.read_text() != text:
            old.append(target.name)
            if not check:
                target.write_text(text)
    if check and old:
        sys.exit("old pages: " + ", ".join(old) + ". Run scripts/build.py")


main()
