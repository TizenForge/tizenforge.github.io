#!/usr/bin/env python3
"""Add ?v=<content hash> to the local asset URLs, so browsers load a changed file fresh.

Run it after you change an asset. With --check, it changes nothing and fails when a stamp is old.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tizenforge.github.io/"
# style.css comes first: its own hash must include the stamps of the fonts.
FILES = ["style.css", "index.html", "android.html", "tools.html", "setup.html"]
URL = re.compile(
    r'(?P<pre>(?:src|href|content)="|url\()(?P<site>' + re.escape(SITE) + r')?'
    r'(?P<path>(?:assets/|style\.css|site\.js)[^"?)#]*)(?:\?v=[0-9a-f]*)?'
)


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


def stamp(text):
    def repl(m):
        if not (ROOT / m["path"]).is_file():
            sys.exit(f"missing asset: {m['path']}")
        return f'{m["pre"]}{m["site"] or ""}{m["path"]}?v={digest(m["path"])}'

    return URL.sub(repl, text)


def main():
    check = "--check" in sys.argv[1:]
    old = []
    for name in FILES:
        path = ROOT / name
        if not path.is_file():
            continue
        text = path.read_text()
        new = stamp(text)
        if new != text:
            old.append(name)
            if not check:
                path.write_text(new)
    if check and old:
        sys.exit("old stamps in " + ", ".join(old) + ": run scripts/stamp.py")


main()
