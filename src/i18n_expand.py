"""Merge 16-language packs into the app catalogue. Fail if any string is missing."""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path

from i18n_meta import NAMES, TAGLINES, TITLES, format_date
from i18n_ui import LANGS, LANG_META, UI  # re-export

ROOT = Path(__file__).resolve().parent
NEW_LANGS = [l for l in LANGS if l not in ("en", "az", "ar", "tr")]


def fill(en: str, existing: dict, pack: dict, kind: str) -> dict:
    out = dict(existing)
    extra = pack.get(en)
    if extra:
        out.update(extra)
    missing = [l for l in LANGS if not (out.get(l) or "").strip()]
    if missing:
        raise KeyError(f"Missing {kind} translations [{', '.join(missing)}]: {en[:160]}")
    return out


def _parse_raw(text: str, index: list[str]) -> dict[str, dict]:
    """Parse ===P001=== / lang: text blocks. Index maps P001 -> English key."""
    chunks = re.split(r"^===P(\d+)===\s*$", text, flags=re.M)
    out: dict[str, dict] = {}
    it = iter(chunks)
    preamble = next(it, "")
    lang_re = re.compile(
        r"^(ru|fr|de|es|pt|id|ur|fa|hi|zh|ja|ko):\s*",
        re.M,
    )
    for num in it:
        body = next(it, "")
        pid = f"P{int(num):03d}"
        if pid not in index:
            # index is list, P001 is [0]
            idx = int(num) - 1
            if idx < 0 or idx >= len(index):
                raise KeyError(f"Unknown paragraph id {pid}")
            en = index[idx]
        else:
            en = index[pid]  # type: ignore
        parts = lang_re.split(body.strip())
        # parts: [pre, lang, text, lang, text, ...]
        if parts and parts[0].strip():
            raise ValueError(f"{pid}: unexpected preamble {parts[0][:80]!r}")
        d = {}
        i = 1
        while i < len(parts):
            lang = parts[i]
            text_ = parts[i + 1].strip()
            d[lang] = text_
            i += 2
        missing = [l for l in NEW_LANGS if l not in d]
        if missing:
            raise KeyError(f"{pid} missing langs: {missing}")
        if en in out:
            # same English reused: translations must match or we keep first
            pass
        else:
            out[en] = d
    return out


def load_paras() -> dict[str, dict]:
    index = json.loads((ROOT / "_paras_en.json").read_text(encoding="utf-8"))
    pack: dict[str, dict] = {}
    raw_dir = ROOT / "i18n"
    files = sorted(raw_dir.glob("paras_batch_*.txt"))
    if not files:
        raise FileNotFoundError("No src/i18n/paras_batch_*.txt files found")
    seen = set()
    for f in files:
        part = _parse_raw(f.read_text(encoding="utf-8"), index)
        for en, d in part.items():
            if en in pack:
                pack[en].update(d)
            else:
                pack[en] = d
        # count pids in file
        for m in re.finditer(r"^===P(\d+)===", f.read_text(encoding="utf-8"), re.M):
            seen.add(int(m.group(1)))
    missing_ids = [i for i in range(1, len(index) + 1) if i not in seen]
    if missing_ids:
        raise KeyError(f"Missing paragraph batches for: {['P'+str(i).zfill(3) for i in missing_ids]}")
    return pack


def expand_apps(apps: list[dict]) -> list[dict]:
    paras_pack = load_paras()
    out = []
    for app in apps:
        a = copy.deepcopy(app)
        a["name"] = fill(app["name"]["en"], app["name"], NAMES, "name")
        a["tagline"] = fill(app["tagline"]["en"], app["tagline"], TAGLINES, "tagline")
        a["updated"] = format_date(app["updated"]["en"], app["updated"])
        # verify all LANGS present in dates
        a["updated"] = fill(app["updated"]["en"], a["updated"], {}, "date")
        secs = []
        for s in app["sections"]:
            title = fill(s["title"]["en"], s["title"], TITLES, "title")
            merged = {lang: [] for lang in LANGS}
            for i, en in enumerate(s["paras"]["en"]):
                existing = {lang: lst[i] for lang, lst in s["paras"].items() if i < len(lst)}
                packed = fill(en, existing, paras_pack, "para")
                for lang in LANGS:
                    merged[lang].append(packed[lang])
            secs.append({"title": title, "paras": merged})
        a["sections"] = secs
        out.append(a)
    return out


# silence unused
_ = LANG_META, UI
