"""The brand kit: one per account, put on every clip that account makes.

It holds a logo (a picture, an animated GIF or a short video), where the logo goes and how big it is, a short line of
text shown under the heading (a handle or a link), and the shape new clips are made in. The caption look itself
(fonts, colours, layout) is the account's default template (studio/templates.py), so the brand kit does not repeat it.

A campaign's own logo and text (studio/creators.py) win over the brand kit for that campaign's clips."""
import json
import re
import threading
from pathlib import Path

from . import config, ctx

LOGO_POS = ("tl", "tc", "tr", "bl", "bc", "br", "full")
LOGO_SIZES = ("s", "m", "l")
LOGO_TYPES = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".mov", ".webm")
DEFAULTS = {"logo": "", "logo_pos": "tr", "logo_size": "m", "note": "", "ratio": "9:16", "on": True}
_lock = threading.Lock()


def _dir() -> Path:
    d = config.user_dir(ctx.uid()) / "brand"
    d.mkdir(parents=True, exist_ok=True)
    return d


def get() -> dict:
    try:
        raw = json.loads((_dir() / "brand.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raw = {}
    return clean({**DEFAULTS, **(raw if isinstance(raw, dict) else {})})


def clean(b: dict) -> dict:
    from . import render
    logo = str(b.get("logo") or "")
    return {"logo": logo if re.fullmatch(r"logo-\w{1,12}\.\w{3,4}", logo) and Path(logo).suffix.lower() in LOGO_TYPES else "",
            "logo_pos": b.get("logo_pos") if b.get("logo_pos") in LOGO_POS else DEFAULTS["logo_pos"],
            "logo_size": b.get("logo_size") if b.get("logo_size") in LOGO_SIZES else DEFAULTS["logo_size"],
            "note": re.sub(r"[\r\n{}\\]", " ", str(b.get("note") or "")).strip()[:60],
            "ratio": render.ratio_of(b.get("ratio")),
            "on": bool(b.get("on", True))}


def _save(b: dict) -> dict:
    b = clean(b)
    f = _dir() / "brand.json"
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(b, indent=1), encoding="utf-8")
    tmp.replace(f)
    return b


def update(patch: dict) -> dict:
    """Change the brand kit's settings (not the logo file: that is set by set_logo)."""
    with _lock:
        b = get()
        b.update({k: v for k, v in (patch or {}).items() if k in DEFAULTS and k != "logo"})
        return _save(b)


def logo_file() -> Path | None:
    b = get()
    f = _dir() / b["logo"] if b["logo"] else None
    return f if f and f.is_file() else None


def set_logo(filename: str) -> dict:
    """Record an uploaded logo (already saved in the brand folder), or remove it with ''."""
    with _lock:
        b = get()
        old = b["logo"]
        b["logo"] = filename
        b = _save(b)
        if old and old != filename:
            (_dir() / old).unlink(missing_ok=True)
        return b


def public() -> dict:
    b = get()
    return dict(b, has_logo=bool(logo_file()))


def extras(campaign_extras: dict = None) -> dict:
    """What goes on the video: the campaign's own logo and line when it has them, else the brand kit's."""
    out = dict(campaign_extras or {})
    b = get()
    if not b["on"]:
        return out
    f = logo_file()
    if f and "logo" not in out:
        out["logo"] = {"path": str(f), "pos": b["logo_pos"], "size": b["logo_size"]}
    if b["note"] and not out.get("note"):
        out["note"] = b["note"]
    return out
