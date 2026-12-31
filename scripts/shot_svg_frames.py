#!/usr/bin/env python3
"""Capture an animated SVG at several timestamps so it can be eyeballed."""
from __future__ import annotations

import asyncio
import pathlib
import sys

from playwright.async_api import async_playwright


async def main(svg_path: str, out_prefix: str, times: list[float], width: int = 1600) -> None:
    svg = pathlib.Path(svg_path).resolve()
    html = f"""<!doctype html><html><body style="margin:0;background:#0d1117;padding:20px">
    <div id="w" style="overflow:hidden;width:{width}px;border-radius:8px">
      {svg.read_text()}
    </div></body></html>"""
    page_file = pathlib.Path("/tmp/_marquee_preview.html")
    page_file.write_text(html)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": width + 40, "height": 160})
        await page.goto(f"file://{page_file}")
        for t in times:
            await page.evaluate(
                "(t) => { const s=document.querySelector('svg'); s.pauseAnimations(); "
                "s.setCurrentTime(t); }",
                t,
            )
            await page.wait_for_timeout(250)
            out = f"{out_prefix}_{str(t).replace('.', 'p')}.png"
            await page.screenshot(path=out)
            print("wrote", out)
        await browser.close()


if __name__ == "__main__":
    path = sys.argv[1]
    prefix = sys.argv[2]
    ts = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0, 8, 16, 24, 32]
    asyncio.run(main(path, prefix, ts))
