#!/usr/bin/env python3
"""Create simple wordmark SVGs for tools that have no published brand icon.

FAISS and LlamaIndex do not publish a standalone logo that can be
hotlinked, so we render a clean typographic mark in the same 0 0 24 24
viewBox as the other icons so the marquee stays visually consistent.
"""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "tools"

MARKS: dict[str, tuple[str, str]] = {
    # slug: (label, hex colour)
    "faiss": ("FAISS", "#3969AC"),
    "llamaindex": ("LlamaIndex", "currentColor"),
    "chromadb": ("ChromaDB", "#F9A825"),
}


def wordmark(label: str, colour: str, width: int = 120) -> str:
    """Return an SVG wordmark, sized to the label's length."""
    height = 32
    size = 22
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <title>{label}</title>
  <rect width="{width}" height="{height}" fill="none"/>
  <text x="{width / 2:.1f}" y="{height / 2 + size * 0.35:.1f}" text-anchor="middle"
    font-family="'Segoe UI',Roboto,Helvetica,Arial,sans-serif" font-size="{size}"
    font-weight="700" fill="{colour}">{label}</text>
</svg>
'''


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, (label, colour) in MARKS.items():
        target = OUT / f"{slug}.svg"
        target.write_text(wordmark(label, colour))
        print(f"wrote {target.name} ({label})")


if __name__ == "__main__":
    main()
