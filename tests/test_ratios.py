"""Clip sizes (9:16, 4:5, 1:1) and the brand kit. Runs against the code directly with its own empty data folder."""
import os
import sys
import tempfile

os.environ["PEAKCUT_DATA"] = tempfile.mkdtemp(prefix="pc-ratios-")
os.environ["DATABASE_URL"] = ""
sys.path.insert(0, ".")
from pathlib import Path  # noqa: E402

from studio import auth, brand, ctx, db, jobs, render, templates  # noqa: E402

db.init()
fails = []


def check(name, ok, extra=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  {extra}" if extra and not ok else ""))
    ok or fails.append(name)


check("three sizes, all 1080 wide", render.RATIOS == {"9:16": 1920, "4:5": 1350, "1:1": 1080})
check("an unknown size is vertical", render.ratio_of("16:9") == "9:16" and render.ratio_of(None) == "9:16")
check("a video's size is kept when known", jobs.clean_options({"ratio": "1:1"})["ratio"] == "1:1")
check("...and made vertical when not", jobs.clean_options({"ratio": "3:2"})["ratio"] == "9:16")
check("outside a clip the frame is 9:16", render.FH() == 1920)

for r, h in render.RATIOS.items():
    tok = render._frame_h.set(h)
    try:
        layout, fg, hook_y, cap_y = render.geometry(1920, 1080, "blur")
        check(f"{r}: the picture, heading and captions fit the frame", fg <= h and 0 < hook_y < cap_y < h, (fg, hook_y, cap_y))
        ass = render.build_ass([{"w": "hello", "s": 0.1, "e": 0.5}], 0, 2, "Heading", templates.legacy()["cap"], [], hook_y, cap_y)
        check(f"{r}: the captions are drawn for a {h} tall frame", f"PlayResY: {h}" in ass)
        check(f"{r}: the bottom logo sits inside the frame", f"H-h-{render._s(300)}" in render._logo_at("br"))
    finally:
        render._frame_h.reset(tok)

u, _ = auth._create("rt@example.com", "Rt", password_hash="x")
with ctx.as_user(u.id):
    check("the brand kit starts empty and vertical", brand.get()["ratio"] == "9:16" and not brand.get()["logo"])
    brand.update({"ratio": "4:5", "note": "@me\n{bad}", "logo_pos": "nowhere", "logo": "../../etc/passwd"})
    b = brand.get()
    check("its size is saved", b["ratio"] == "4:5")
    check("its tagline is one clean line", b["note"] == "@me  bad", b["note"])
    check("a wrong logo place falls back", b["logo_pos"] == "tr")
    check("the logo file can't be set by hand", b["logo"] == "")
    check("without a logo only the tagline goes on clips", brand.extras(None) == {"note": "@me  bad"})
    (brand._dir() / "logo-abc.png").write_bytes(b"x")
    brand.set_logo("logo-abc.png")
    e = brand.extras(None)
    check("with a logo it goes on clips", e.get("logo", {}).get("path", "").endswith("logo-abc.png"))
    camp = {"logo": {"path": "/c.png", "pos": "tl", "size": "s"}, "note": "campaign line"}
    check("a campaign's own logo and line win", brand.extras(camp) == camp)
    brand.update({"on": False})
    check("switched off, nothing is added", brand.extras(None) == {})
    brand.update({"on": True})
    job = jobs.create({"name": "x", "path": "/nowhere.mp4"}, {}, enqueue=False)
    check("a new video starts in the brand kit's size", job["options"]["ratio"] == "4:5")
    job2 = jobs.create({"name": "x", "path": "/nowhere.mp4"}, {"ratio": "1:1"}, enqueue=False)
    check("...unless the video picks its own", job2["options"]["ratio"] == "1:1")
    brand.set_logo("")
    check("removing the logo deletes its file", not (brand._dir() / "logo-abc.png").exists())

print("ALL PASSED" if not fails else f"{len(fails)} FAILED")
sys.exit(1 if fails else 0)
