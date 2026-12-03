"""Génère les livrets PDF de la doc humaine à partir de DOCS/_interne/sources_pdf/*.md.

Usage (depuis la racine du dépôt, venv activé) :
    python tools/build_pdf.py          # tous les livrets
    python tools/build_pdf.py 03       # seulement ceux dont le nom commence par 03

Chaque source commence par un en-tête :
    ---
    titre: Matériel
    sous_titre: ...
    version: 0.1.0
    date: 2 décembre 2026
    public: ...
    couverture: oui        (non = simple bandeau, pour les documents courts)
    ---
Le PDF est écrit dans DOCS/ avec le nom de la source en majuscules (03_materiel.md -> 03_MATERIEL.pdf).
On ne modifie jamais un PDF à la main : on modifie la source, on augmente la version, on relance ce script.
"""
import html
import pathlib
import re
import subprocess
import sys
import tempfile

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "DOCS" / "_interne" / "sources_pdf"
OUT = ROOT / "DOCS"
CSS = SRC / "style.css"
CHROMES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]
STATUTS = {
    "DÉCLARÉ": "declare", "ORIENTATION": "orientation", "PROPOSITION": "proposition",
    "À VALIDER": "avalider", "EXCLU": "exclu", "REMPLACÉE": "remplacee",
    "À VÉRIFIER": "averifier", "INCONNU": "inconnu", "À DÉFINIR": "avalider",
}


def find_chrome():
    for c in CHROMES:
        if pathlib.Path(c).exists():
            return c
    sys.exit("Chrome ou Edge introuvable : installez l'un des deux, ou ajoutez son chemin dans CHROMES.")


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit("En-tête --- manquant")
    meta = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    return meta, text[m.end():]


def blank_before_blocks(text):
    """Ajoute une ligne vide avant une liste ou un tableau collé à un paragraphe (sinon markdown ne les reconnaît pas)."""
    out, prev = [], ""
    block = re.compile(r"^\s*([-*+] |\d+\. |\|)")
    for line in text.splitlines():
        if block.match(line) and prev.strip() and not block.match(prev) and not prev.lstrip().startswith(("#", "<")):
            out.append("")
        elif line.startswith("> ") and block.match(line[2:]) and prev.startswith("> ") and not block.match(prev[2:]):
            out.append(">")
        out.append(line)
        prev = line
    return "\n".join(out)


def tag_statuts(h):
    alt = "|".join(re.escape(s) for s in STATUTS)
    def rep(m):
        cls = STATUTS[m.group(1)]
        return f'<span class="tag tag-{cls}">[{m.group(1)}{m.group(2)}]</span>'
    return re.sub(rf"\[({alt})([^\]<]*)\]", rep, h)


def wide_tables(h):
    def rep(m):
        n = m.group(0).count("<th")
        return m.group(0).replace("<table>", '<table class="wide">', 1) if n >= 6 else m.group(0)
    return re.sub(r"<table>.*?</tr>", rep, h, flags=re.S)


def build(src, chrome):
    meta, body = parse(src.read_text(encoding="utf-8"))
    md = markdown.Markdown(extensions=["tables", "toc", "fenced_code", "sane_lists", "attr_list", "md_in_html", "nl2br"],
                           extension_configs={"toc": {"toc_depth": "1-2", "title": ""}})
    content = wide_tables(tag_statuts(md.convert(blank_before_blocks(body))))
    e = {k: html.escape(v) for k, v in meta.items()}
    footer = f'{meta.get("titre", "")} · v{meta.get("version", "?")}'.replace('"', "'")
    court = meta.get("couverture", "oui") == "non"
    first = "" if court else "@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }"
    if court:
        head = (f'<header class="bandeau"><h1 class="titre">{e.get("titre","")}</h1>'
                f'<p>{e.get("sous_titre","")}</p><p class="meta">Version {e.get("version","")} · {e.get("date","")}'
                f' · Public : {e.get("public","")}</p></header>')
    else:
        head = (f'<section class="couverture"><p class="projet">Projet annuel ESGI M2 · BCI / EEG</p>'
                f'<h1 class="titre">{e.get("titre","")}</h1><p class="sous-titre">{e.get("sous_titre","")}</p>'
                f'<table class="meta"><tr><th>Version</th><td>{e.get("version","")}</td></tr>'
                f'<tr><th>Date</th><td>{e.get("date","")}</td></tr>'
                f'<tr><th>Public</th><td>{e.get("public","")}</td></tr></table>'
                f'<p class="note-version">0.x = brouillon non validé par l\'équipe · 1.0 = validé en réunion</p></section>')
    page = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{e.get("titre","")}</title>'
            f'<style>{CSS.read_text(encoding="utf-8")}</style>'
            f'<style>@page {{ @bottom-left {{ content: "{footer}"; }} }} {first}</style></head>'
            f'<body class="{"court" if court else ""}">{head}{content}</body></html>')
    out = OUT / (src.stem.upper() + ".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        h = pathlib.Path(tmp) / "page.html"
        h.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", h.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(f"{out.relative_to(ROOT)}  (v{meta.get('version')})")


def main():
    chrome = find_chrome()
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    sources = sorted(p for p in SRC.glob("*.md") if p.name.startswith(prefix))
    if not sources:
        sys.exit(f"Aucune source dans {SRC} pour « {prefix} »")
    for s in sources:
        build(s, chrome)


if __name__ == "__main__":
    main()
