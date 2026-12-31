#!/usr/bin/env python3
"""Render a GitHub-flavoured Markdown README in Chromium for visual review."""
from __future__ import annotations

import asyncio
import pathlib
import subprocess
import sys

from playwright.async_api import async_playwright

README_CSS = """
<style>
  :root { color-scheme: light dark; }
  body { margin:0; background:#0d1117; color:#e6edf3;
         font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
  .wrap { max-width: 980px; margin: 0 auto; padding: 28px 36px 60px; }
  .markdown-body { font-size: 16px; line-height: 1.6; }
  .markdown-body h1 { font-size: 2em; padding-bottom:.3em; border-bottom:1px solid #21262d; }
  .markdown-body h2 { font-size: 1.5em; padding-bottom:.3em; border-bottom:1px solid #21262d; }
  .markdown-body h3 { font-size: 1.25em; }
  .markdown-body a { color:#4493f8; text-decoration:none; }
  .markdown-body code { background:#161b22; padding:.2em .4em; border-radius:6px; font-size:85%; }
  .markdown-body pre { background:#161b22; padding:16px; border-radius:6px; overflow:auto; }
  .markdown-body pre code { background:none; padding:0; }
  .markdown-body ul { padding-left:2em; }
  .markdown-body li { margin:.25em 0; }
  .markdown-body img { max-width:100%; }
  .markdown-body hr { height:.25em; background:#21262d; border:0; margin:24px 0; }
  .markdown-body strong { font-weight:600; }
</style>
"""


async def main(readme: str, out_prefix: str, pages: int = 3) -> None:
    md = pathlib.Path(readme).resolve().read_text()
    html = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html", "--wrap=none"],
        input=md, capture_output=True, text=True, check=True,
    ).stdout
    page_html = f"<!doctype html><html><head><meta charset='utf-8'>{README_CSS}</head>" \
                f"<body><div class='wrap markdown-body'>{html}</div></body></html>"
    # Write the preview next to the README so relative image paths resolve.
    tmp = pathlib.Path(readme).resolve().parent / "_readme_preview.html"
    tmp.write_text(page_html)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1100, "height": 1000})
        await page.goto(f"file://{tmp}")
        await page.wait_for_timeout(1500)
        imgs = await page.evaluate("Array.from(document.images).map(i => [i.getAttribute('src'), i.naturalWidth])")
        for src, nat in imgs:
            status = "OK " if nat > 0 else "BROKEN"
            print(f"{status} {src} naturalWidth={nat}")
        total = await page.evaluate("document.body.scrollHeight")
        print("total height:", total)
        step = max(1, (total // pages) - 100)
        for i in range(pages):
            await page.evaluate(f"window.scrollTo(0, {i * step})")
            await page.wait_for_timeout(700)
            out = f"{out_prefix}_p{i+1}.png"
            await page.screenshot(path=out)
            print("wrote", out)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3))
