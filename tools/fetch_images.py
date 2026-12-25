#!/usr/bin/env python3
"""Download freely licensed Wikimedia Commons photographs for the margin.

Keeps a file only when its license short name is public domain, CC0,
CC BY, or CC BY-SA. Writes images/photos/CREDITS.md.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images" / "photos"
API = "https://commons.wikimedia.org/w/api.php"
UA = "LinuxBook/1.0 (educational literate-programming book; local build)"

# (local name, commons file title without the File: prefix)
CANDIDATES = [
    ("ken-dennis.jpg", "Ken Thompson and Dennis Ritchie.jpg"),
    ("teletype.jpg", "Teletype_Model_33_ASR.jpg"),
    ("teletype.jpg", "ASR-33_Teletype.jpg"),
    ("teletype.jpg", "Teletype-IMG 7283.jpg"),
    ("vt100.jpg", "DEC VT100 terminal.jpg"),
    ("vt100.jpg", "VT100_ADDS.jpg"),
    ("pdp11.jpg", "PDP-11-70.jpg"),
    ("pdp11.jpg", "PDP-11 70.jpg"),
    ("pdp11.jpg", "Dec-pdp-11-70.jpg"),
    ("linus.jpg", "Linux.conf.au 2009 linus torvalds.jpg"),
    ("linus.jpg", "Linus Torvalds.jpeg"),
    ("grace-hopper.jpg", "Grace Hopper and UNIVAC.jpg"),
    ("grace-hopper.jpg", "Commodore Grace M. Hopper, USN (covered).jpg"),
    ("ada.jpg", "Ada Byron daguerreotype by Antoine Claudet 1843 or 1850 - cropped.png"),
    ("ada.jpg", "Ada Lovelace portrait.jpg"),
    ("hamilton.jpg", "Margaret Hamilton - restoration.jpg"),
    ("eniac.jpg", "Eniac.jpg"),
    ("von-neumann.jpg", "John von Neumann.jpg"),
    ("dijkstra.jpg", "Edsger Wybe Dijkstra.jpg"),
    ("guido.jpg", "Guido van Rossum OSCON 2006.jpg"),
    ("guido.jpg", "Guido-portrait-2014-drc.jpg"),
    ("stroustrup.jpg", "Bjarne Stroustrup.jpg"),
    ("tbl.jpg", "Tim Berners-Lee April 2009.jpg"),
    ("nord.jpg", "KDE 4.0 Release Event-Haavard Nord-1.jpg"),
    ("mattis.png", "Peter Mattis.png"),
    ("kimball.png", "Spencer Kimball.png"),
    ("stallman.jpg", "Richard Stallman at Linxure 2009.jpg"),
    ("stallman.jpg", "Richard Stallman - Fête de l'Humanité 2014 - 010.jpg"),
    ("kernighan.jpg", "Brian Kernighan in 2012 at Bell Labs.jpg"),
    ("kernighan.jpg", "Brian Kernighan.jpg"),
    ("knuth.jpg", "Donald Knuth at a reception for the Open Content Alliance.jpg"),
    ("knuth.jpg", "KnuthAtOpenContentAlliance.jpg"),
    ("tukey.jpg", "John Tukey.jpg"),
    ("tukey.jpg", "John Wilder Tukey.jpg"),
    ("brooks.jpg", "Fred Brooks.jpg"),
    ("brooks.jpg", "Frederick Brooks.jpg"),
    ("punchcard.jpg", "IBM Port-A-Punch.jpg"),
    ("punchcard.jpg", "Punch card IBM.jpg"),
    ("punchcard.jpg", "Used Punchcard (5151286161).jpg"),
    ("core-memory.jpg", "KL CoreMemory.jpg"),
    ("core-memory.jpg", "Magnetic-core memory.jpg"),
    ("sgi.jpg", "SGI Octane.jpg"),
    ("sgi.jpg", "Silicon Graphics Indy.jpg"),
    ("teapot.png", "Utah teapot simple 2.png"),
    ("teapot.png", "Utah teapot.png"),
    ("pillars.jpg", "Pillars of creation 2014 HST WFC3-UVIS full-res.jpg"),
    ("blue-marble.jpg", "The Blue Marble (remastered).jpg"),
    ("blue-marble.jpg", "The Earth seen from Apollo 17.jpg"),
    ("grub.png", "GNU GRUB 2.02 on Arch Linux.png"),
    ("grub.png", "Grub2.png"),
    ("library.jpg", "Card catalog.jpg"),
    ("library.jpg", "Card catalogue.jpg"),
    ("library.jpg", "NYC Public Library Card Catalog.jpg"),
    ("workbench.jpg", "Woodworking hand tools.jpg"),
    ("bell-labs.jpg", "Bell Labs Holmdel.jpg"),
    ("bell-labs.jpg", "Bell Labs Holmdel 2.jpg"),
    ("terminal-room.jpg", "Computer terminal room.jpg"),
]


def _get(url: str) -> dict:
    delay = 2.0
    for attempt in range(5):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                data = json.load(resp)
            time.sleep(1.6)
            return data
        except urllib.error.HTTPError as exc:
            if exc.code != 429 or attempt == 4:
                raise
            time.sleep(delay)
            delay *= 2
    raise RuntimeError("unreachable")


def api_info(title: str) -> dict | None:
    params = {
        "action": "query",
        "titles": "File:" + title,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime",
        "iiurlwidth": "1000",
        "format": "json",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    data = _get(url)
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        if "missing" in page:
            return None
        info = (page.get("imageinfo") or [None])[0]
        return info
    return None


def license_ok(info: dict) -> str | None:
    meta = info.get("extmetadata") or {}
    short = (meta.get("LicenseShortName") or {}).get("value", "")
    clean = short.replace("\n", " ").strip()
    allowed_prefixes = (
        "Public domain",
        "PD",
        "CC0",
        "CC BY-SA",
        "CC BY ",
        "CC-BY-SA",
        "CC-BY ",
    )
    # Reject NC and ND explicitly even if a prefix matched loosely.
    upper = clean.upper()
    if "NC" in upper.split("-") or "-NC" in upper or " NC" in upper:
        return None
    if "-ND" in upper or " ND" in upper:
        return None
    if clean.startswith("CC BY-SA") or clean.startswith("CC-BY-SA"):
        return clean
    if clean.startswith("CC BY") or clean.startswith("CC-BY"):
        # "CC BY" but not "CC BY-NC..." already filtered
        if "SA" in upper or clean.upper().startswith("CC BY"):
            # CC BY, CC BY 2.0, CC BY-SA already handled
            if "NC" in upper:
                return None
            return clean
    if "PUBLIC DOMAIN" in upper or upper.startswith("PD") or "CC0" in upper:
        return clean
    return None


def artist(info: dict) -> str:
    meta = info.get("extmetadata") or {}
    raw = (meta.get("Artist") or {}).get("value", "Wikimedia Commons")
    # Strip tags roughly
    import re
    text = re.sub(r"<[^>]+>", " ", raw)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:180] or "Wikimedia Commons"


def search_titles(query: str) -> list[str]:
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srnamespace": "6",
        "srlimit": "6",
        "format": "json",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    data = _get(url)
    titles = []
    for hit in data.get("query", {}).get("search", []):
        title = hit.get("title", "")
        if title.startswith("File:"):
            titles.append(title[len("File:") :])
    return titles


SEARCHES = [
    ("teletype.jpg", "Teletype Model 33"),
    ("pdp11.jpg", "PDP-11 minicomputer"),
    ("grace-hopper.jpg", "Grace Hopper"),
    ("ada.jpg", "Ada Lovelace"),
    ("hamilton.jpg", "Margaret Hamilton NASA software"),
    ("eniac.jpg", "ENIAC computer"),
    ("von-neumann.jpg", "John von Neumann portrait"),
    ("dijkstra.jpg", "Edsger Dijkstra"),
    ("guido.jpg", "Guido van Rossum"),
    ("stroustrup.jpg", "Bjarne Stroustrup"),
    ("tbl.jpg", "Tim Berners-Lee"),
    ("stallman.jpg", "Richard Stallman"),
    ("kernighan.jpg", "Brian Kernighan"),
    ("knuth.jpg", "Donald Knuth"),
    ("tukey.jpg", "John Tukey statistician"),
    ("brooks.jpg", "Fred Brooks computer"),
    ("punchcard.jpg", "IBM punch card"),
    ("core-memory.jpg", "magnetic-core memory"),
    ("sgi.jpg", "Silicon Graphics workstation"),
    ("teapot.png", "Utah teapot"),
    ("pillars.jpg", "Pillars of Creation Hubble"),
    ("blue-marble.jpg", "Blue Marble Apollo 17"),
    ("grub.png", "GNU GRUB"),
    ("library.jpg", "library card catalog"),
    ("bell-labs.jpg", "Bell Labs Holmdel"),
    ("workbench.jpg", "hand tools workbench"),
]


def save_title(local: str, title: str, have: set[str], credits: list) -> bool:
    if local in have:
        return True
    print(f"lookup {title}")
    try:
        info = api_info(title)
    except Exception as exc:
        print(f"  error {exc}")
        return False
    if not info:
        print("  missing")
        return False
    lic = license_ok(info)
    if not lic:
        short = (info.get("extmetadata") or {}).get("LicenseShortName", {}).get("value", "?")
        print(f"  skip license: {short}")
        return False
    url = info.get("thumburl") or info.get("url")
    if not url:
        print("  no url")
        return False
    mime = info.get("mime") or ""
    if "svg" in mime:
        print("  skip svg")
        return False
    dest = OUT / local
    print(f"  save {local} ({lic})")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        dest.write_bytes(resp.read())
    time.sleep(0.5)
    have.add(local)
    page = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(
        title.replace(" ", "_")
    )
    credits.append((local, title, artist(info), lic, page))
    return True


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    have = {p.name for p in OUT.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"}}
    credits = []
    for local, query in SEARCHES:
        if local in have:
            continue
        print(f"search {query}")
        try:
            titles = search_titles(query)
        except Exception as exc:
            print(f"  error {exc}")
            continue
        for title in titles:
            if save_title(local, title, have, credits):
                break

    # Rebuild credits from a sidecar if we skipped existing files.
    # Always rewrite from this run's downloads plus any previous CREDITS lines
    # is messy; write only what we downloaded this run, and append a note
    # to re-run with --refresh. Simpler: store credits.json cumulatively.
    sidecar = OUT / "credits.json"
    previous = []
    if sidecar.exists():
        previous = json.loads(sidecar.read_text())
    by_local = {row["file"]: row for row in previous}
    for local, title, who, lic, page in credits:
        by_local[local] = {
            "file": local,
            "commons": title,
            "artist": who,
            "license": lic,
            "page": page,
        }
    rows = sorted(by_local.values(), key=lambda r: r["file"])
    sidecar.write_text(json.dumps(rows, indent=2) + "\n")
    lines = [
        "# Photograph credits",
        "",
        "Margin photographs are from Wikimedia Commons.",
        "Only public-domain, CC0, CC BY, and CC BY-SA files are kept.",
        "",
        "| File | Commons title | Creator | License |",
        "|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| `{row['file']}` | [{row['commons']}]({row['page']}) | {row['artist']} | {row['license']} |"
        )
    lines.append("")
    (OUT / "CREDITS.md").write_text("\n".join(lines))
    print(f"have {len(list(OUT.glob('*.jpg'))) + len(list(OUT.glob('*.png')))} images")


if __name__ == "__main__":
    main()
