"""Build the public Keyrotor documentation only; never package the local backend."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "dist"
PAGES = ("index.html", "docs.html", "accesibilidad.html", "privacidad.html", "404.html", "ampliacion.html")
PUBLIC = PAGES + ("README.md", "LICENSE", "site.webmanifest")

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.scripts = []
        self.inline = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append((tag, key, a[key]))
        if tag == "script" and not a.get("src") and a.get("type", "").lower() in ("", "text/javascript", "application/javascript", "module"):
            self.inline = []

    def handle_data(self, data):
        if self.inline is not None:
            self.inline.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.inline is not None:
            self.scripts.append("".join(self.inline))
            self.inline = None

def main():
    allowed = set(PUBLIC)
    manifest = json.loads((ROOT / "site.webmanifest").read_text(encoding="utf-8"))
    if manifest.get("start_url") != "./" or manifest.get("scope") != "./":
        raise ValueError("Manifest must remain scoped to the Keyrotor project path")
    for name in PAGES:
        source = (ROOT / name).read_text(encoding="utf-8")
        page = Page()
        page.feed(source)
        for tag, key, value in page.refs:
            u = urlsplit(value)
            if tag == "script" and key == "src":
                raise ValueError(f"{name}: external script dependency is not permitted")
            if u.scheme in ("https", "http", "mailto", "tel", "data") and not u.username and not u.password:
                continue
            if u.scheme or u.netloc or value.startswith(("/", "\\")):
                raise ValueError(f"{name}: invalid local URL")
            path = unquote(u.path)
            if path and path not in allowed:
                raise ValueError(f"{name}: target is not in publication allowlist: {path}")
        for script in page.scripts:
            subprocess.run(["node", "--check", "-"], input=script, text=True, check=True)
    if DEST.exists():
        if DEST.is_symlink() or not DEST.is_dir():
            raise ValueError("Unsafe output directory")
        shutil.rmtree(DEST)
    DEST.mkdir()
    for name in PUBLIC:
        src = ROOT / name
        if not src.is_file() or src.is_symlink():
            raise ValueError(f"Unsafe publication source: {name}")
        shutil.copyfile(src, DEST / name)
    assert {p.name for p in DEST.iterdir()} == allowed
    print(f"STATIC_PAGES_PASS pages={len(PAGES)} files={len(PUBLIC)}")

if __name__ == "__main__":
    main()
