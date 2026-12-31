#!/usr/bin/env python3
"""Screenshot an animated SVG at real-time offsets (no pauseAnimations).

Pausing SMIL and calling setCurrentTime() is unreliable in Chromium for
animateTransform, so this script just waits wall-clock time and shoots.
"""
from __future__ import annotations

import asyncio
import pathlib
import sys

from playwright.async_api import async_playwright


async def main(svg_path: str, out_prefix: str, waits: list[float], width: int = 1500) -> None:
    svg = pathlib.Path(svg_path).resolve()
    html = f"""<!doctype html><html><body style="margin:0;background:#0d1117;padding:16px">
    <div style="overflow:hidden;width:{width}px">{svg.read_text()}</div></body></html>"""
    page_file = pathlib.Path("/tmp/_marquee_live.html")
    page_file.write_text(html)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": width + 32, "height": 140})
        await page.goto(f"file://{page_file}")
        await page.wait_for_timeout(400)
        elapsed = 0.0
        for w in waits:
            await page.wait_for_timeout(int(w * 1000))
            elapsed += w
            out = f"{out_prefix}_t{elapsed:.0f}.png"
            await page.screenshot(path=out)
            print("wrote", out)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(",")]))
