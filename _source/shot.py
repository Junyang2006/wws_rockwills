#!/usr/bin/env python3
"""QA screenshots. Usage: python3 _source/shot.py index [about ...]
Writes _source/shots/<lang>-<page>-<width>{-full,-fold}.png
Needs PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers in this cloud workspace."""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_source" / "shots"
OUT.mkdir(exist_ok=True)
pages = sys.argv[1:] or ["index"]
widths = [(375, 812), (1280, 800)]
FOLD_ONLY = [(1440, 900)]

with sync_playwright() as p:
    b = p.chromium.launch()
    for page in pages:
        for lang, path in (("en", f"{page}.html"), ("zh", f"cn/{page}.html")):
            for w, h in widths:
                ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                    is_mobile=w < 640, has_touch=w < 640)
                pg = ctx.new_page()
                errors = []
                pg.on("console", lambda m: errors.append(m.text) if m.type == "error" and "font" not in m.text and "ERR_FAILED" not in m.text else None)
                pg.on("pageerror", lambda e: errors.append(str(e)))
                pg.goto((ROOT / path).as_uri())
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(OUT / f"{lang}-{page}-{w}-fold.png"))
                pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))")
                pg.wait_for_timeout(700)
                pg.screenshot(path=str(OUT / f"{lang}-{page}-{w}-full.png"), full_page=True)
                over = pg.evaluate("document.documentElement.scrollWidth") - w
                print(f"{lang}/{page} @{w}: horizontal overflow={over}px, js errors={errors or 'none'}")
                ctx.close()
            for w, h in FOLD_ONLY:
                ctx = b.new_context(viewport={"width": w, "height": h})
                pg = ctx.new_page(); pg.goto((ROOT / path).as_uri()); pg.wait_for_timeout(400)
                pg.screenshot(path=str(OUT / f"{lang}-{page}-{w}-fold.png")); ctx.close()
    b.close()
