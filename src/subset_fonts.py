#!/usr/bin/env python3
"""Subset self-hosted fonts to glyphs actually used on the site."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "fonts"

sys.path.insert(0, str(Path(__file__).parent))
from apps import APPS
from i18n_expand import expand_apps, load_paras
from i18n_meta import NAMES, TAGLINES, TITLES, format_date
from i18n_ui import LANGS, LANG_META, UI

INSTRUMENT = "/usr/share/fonts/truetype/sand-box/google/Instrument Sans/InstrumentSans-VariableFont_wdth,wght.ttf"
INSTRUMENT_IT = "/usr/share/fonts/truetype/sand-box/google/Instrument Sans/InstrumentSans-Italic-VariableFont_wdth,wght.ttf"
NEWSREADER = "/usr/share/fonts/truetype/sand-box/google/Newsreader/Newsreader-VariableFont_opsz,wght.ttf"
NASKH = "/usr/share/fonts/truetype/sand-box/google/Noto Naskh Arabic/NotoNaskhArabic-VariableFont_wght.ttf"
# fallbacks if sand-box paths differ
NOTO_SANS = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"
DEVANAGARI = "/usr/share/fonts/truetype/sand-box/google/Noto Sans Devanagari/NotoSansDevanagari-VariableFont_wdth,wght.ttf"
CJK_TTC = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def find_font(path: str, *globs: str) -> str:
    p = Path(path)
    if p.exists():
        return str(p)
    from glob import glob
    for g in globs:
        hits = glob(g)
        if hits:
            return hits[0]
    raise FileNotFoundError(path)


def collect_text() -> str:
    parts: list[str] = []
    parts.append("NibrasCode m.nibrascode.com Mahir Aliyev nibrascode@gmail.com Package Google Play GitHub")
    parts.append("0123456789 ← → — – · • « » “ ” ‘ ’ …")
    for meta in LANG_META.values():
        parts.append(meta["name"])
    for d in UI.values():
        parts.extend(d.values())
    for pack in (TITLES, NAMES, TAGLINES):
        for d in pack.values():
            parts.extend(d.values())
    for app in APPS:
        for lang, name in app["name"].items():
            parts.append(name)
        for lang, t in app["tagline"].items():
            parts.append(t)
        parts.append(app["package"])
        dated = format_date(app["updated"]["en"], app["updated"])
        parts.extend(dated.values())
        for s in app["sections"]:
            parts.extend(s["title"].values())
            for lst in s["paras"].values():
                parts.extend(lst)
    paras = load_paras()
    for d in paras.values():
        parts.extend(d.values())
    return "".join(parts)


def unicodes_for(text: str, predicate) -> str:
    chars = sorted({c for c in text if predicate(c)})
    # always keep basic punctuation and space if any of script used, plus common marks
    return "".join(chars)


def is_latin(c: str) -> bool:
    o = ord(c)
    return (
        (0x20 <= o <= 0x024F)
        or (0x1E00 <= o <= 0x1EFF)
        or c in "—–‘’“”…·•←→"
        or (0x2000 <= o <= 0x206F)
    )


def is_arabic(c: str) -> bool:
    o = ord(c)
    return (
        (0x0600 <= o <= 0x06FF)
        or (0x0750 <= o <= 0x077F)
        or (0x08A0 <= o <= 0x08FF)
        or (0xFB50 <= o <= 0xFDFF)
        or (0xFE70 <= o <= 0xFEFF)
        or (0x200C <= o <= 0x200F)  # ZWNJ/ZWJ/LRM/RLM
    )


def is_cyrillic(c: str) -> bool:
    o = ord(c)
    return (0x0400 <= o <= 0x04FF) or (0x0500 <= o <= 0x052F)


def is_deva(c: str) -> bool:
    o = ord(c)
    return (0x0900 <= o <= 0x097F) or (0xA8E0 <= o <= 0xA8FF)


def is_cjk(c: str) -> bool:
    o = ord(c)
    return (
        (0x1100 <= o <= 0x11FF)
        or (0x2E80 <= o <= 0x31FF)
        or (0x3200 <= o <= 0x9FFF)
        or (0xA960 <= o <= 0xA97F)
        or (0xAC00 <= o <= 0xD7AF)
        or (0xF900 <= o <= 0xFAFF)
        or (0xFF00 <= o <= 0xFFEF)
        or (0x20000 <= o <= 0x2FA1F)
    )


def subset(src: str, dest: Path, text: str, extra: list[str] | None = None) -> None:
    if not text:
        print(f"skip empty {dest.name}")
        return
    tmp = dest.with_suffix(".txt")
    tmp.write_text(text, encoding="utf-8")
    cmd = [
        "pyftsubset",
        src,
        f"--text-file={tmp}",
        "--flavor=woff2",
        f"--output-file={dest}",
        "--layout-features=*",
        "--desubroutinize",
        "--no-hinting",
    ]
    if extra:
        cmd.extend(extra)
    print("subset", dest.name, "chars", len(set(text)), "...")
    subprocess.run(cmd, check=True)
    tmp.unlink(missing_ok=True)
    print("  ->", dest.stat().st_size, "bytes")


def subset_cjk(text: str, dest: Path) -> None:
    """Subset JP, KR and SC faces into separate woff2 files (CFF merge unsupported)."""
    import tempfile

    chars = unicodes_for(text, is_cjk)
    if not chars:
        print("no CJK")
        return
    tmpdir = Path(tempfile.mkdtemp(prefix="cjk-sub-"))
    text_file = tmpdir / "cjk.txt"
    text_file.write_text(chars, encoding="utf-8")
    # 0=JP, 1=KR, 2=SC
    mapping = ((0, "JP"), (1, "KR"), (2, "SC"))
    for idx, name in mapping:
        out = FONTS / f"NotoSansCJK-{name}.woff2"
        cmd = [
            "pyftsubset",
            CJK_TTC,
            f"--font-number={idx}",
            f"--text-file={text_file}",
            "--flavor=woff2",
            f"--output-file={out}",
            "--layout-features=*",
            "--desubroutinize",
            "--no-hinting",
        ]
        print("subset CJK", name, "...")
        subprocess.run(cmd, check=True)
        print("  ->", out.stat().st_size, "bytes")
    (FONTS / "NotoSansCJK.woff2").unlink(missing_ok=True)


def main() -> None:
    # Touch expand so missing trans fail early; we don't need the result for glyphs
    # (apps already have 4 langs; packs have the rest)
    text = collect_text()
    print("collected", len(set(text)), "unique chars,", len(text), "total")

    inst = find_font(INSTRUMENT, "/usr/share/fonts/truetype/sand-box/google/Instrument Sans/*wght.ttf")
    inst_it = find_font(INSTRUMENT_IT, "/usr/share/fonts/truetype/sand-box/google/Instrument Sans/*Italic*.ttf")
    news = find_font(NEWSREADER, "/usr/share/fonts/truetype/sand-box/google/Newsreader/*wght.ttf")
    naskh = find_font(NASKH, "/usr/share/fonts/truetype/**/NotoNaskhArabic*.ttf")
    noto = find_font(NOTO_SANS, "/usr/share/fonts/truetype/**/NotoSans-Variable*.ttf")
    deva = find_font(DEVANAGARI, "/usr/share/fonts/truetype/**/NotoSansDevanagari*.ttf")

    latin = unicodes_for(text, is_latin)
    # keep a modest extra punctuation set
    latin += " ()[]{}<>,.;:!?@#%&*/\\|+-=_\"'`$€£¥"
    subset(inst, FONTS / "InstrumentSans.woff2", latin)
    subset(inst_it, FONTS / "InstrumentSans-Italic.woff2", latin)
    subset(news, FONTS / "Newsreader.woff2", latin)
    # drop unused italic Newsreader to save size if present
    (FONTS / "Newsreader-Italic.woff2").unlink(missing_ok=True)

    subset(naskh, FONTS / "NotoNaskhArabic.woff2", unicodes_for(text, is_arabic) + " .,:;!?()[]«»-—–")
    subset(noto, FONTS / "NotoSansCyrillic.woff2", unicodes_for(text, is_cyrillic) + " .,:;!?()[]-—–«»")
    subset(deva, FONTS / "NotoSansDevanagari.woff2", unicodes_for(text, is_deva) + " .,:;!?()[]-—–")
    subset_cjk(text, FONTS / "NotoSansCJK-SC.woff2")
    print("done")


if __name__ == "__main__":
    main()
