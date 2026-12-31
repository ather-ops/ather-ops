#!/usr/bin/env python3
"""Build the animated "Tools" marquee for the profile README.

The output is a single self-contained SVG that GitHub renders inline:
a single row of tool logos that scrolls right-to-left, reverses at the
end, and repeats forever with no visible scrollbar and no progress bar.

Every logo is inlined as a <g> transform of the original SVG content, so
the asset does not depend on any external host.  Logos whose brand mark
is near-black (or uses currentColor) are recoloured to a light slate so
they stay visible on a dark GitHub background.
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOLS = ROOT / "assets" / "tools"
OUT = ROOT / "assets" / "tools-marquee.svg"

# Logos that need recolouring to stay visible on a dark background.
DARK_FILLS = {
    "github": "#c9d1d9",
    "anthropic": "#c9d1d9",
    "numpy": "#5b8fc9",
    "pandas": "#7a6fc4",
    "sqlite": "#6fa8dc",
    "vercel": "#ffffff",
}

# Logo order for the marquee. Each entry: (svg filename, label)
SEQUENCE: list[tuple[str, str]] = [
    ("python.svg", "Python"),
    ("numpy.svg", "NumPy"),
    ("pandas.svg", "pandas"),
    ("scipy.svg", "SciPy"),
    ("scikit-learn.svg", "scikit-learn"),
    ("matplotlib.svg", "Matplotlib"),
    ("jupyter.svg", "Jupyter"),
    ("pytorch.svg", "PyTorch"),
    ("tensorflow.svg", "TensorFlow"),
    ("meta-ai.svg", "Meta AI"),
    ("qdrant.svg", "Qdrant"),
    ("milvus.svg", "Milvus"),
    ("huggingface.svg", "Hugging Face"),
    ("anthropic.svg", "Anthropic"),
    ("googlegemini.svg", "Gemini"),
    ("groq.svg", "Groq"),
    ("fastapi.svg", "FastAPI"),
    ("streamlit.svg", "Streamlit"),
    ("gradio.svg", "Gradio"),
    ("docker.svg", "Docker"),
    ("amazon-web-services.svg", "AWS"),
    ("google-cloud.svg", "Google Cloud"),
    ("vercel.svg", "Vercel"),
    ("supabase.svg", "Supabase"),
    ("postgresql.svg", "PostgreSQL"),
    ("sqlite.svg", "SQLite"),
    ("sqlalchemy.svg", "SQLAlchemy"),
    ("google-sheets.svg", "Google Sheets"),
    ("n8n.svg", "n8n"),
    ("pytest.svg", "pytest"),
    ("git.svg", "Git"),
    ("github.svg", "GitHub"),
    ("vscode.svg", "VS Code"),
    ("linkedin.svg", "LinkedIn"),
    ("gmail.svg", "Gmail"),
    ("leetcode.svg", "LeetCode"),
    ("kaggle.svg", "Kaggle"),
    ("react.svg", "React"),
    ("nodejs.svg", "Node.js"),
    ("typescript.svg", "TypeScript"),
    ("tailwindcss.svg", "Tailwind CSS"),
    ("figma.svg", "Figma"),
]

LOGO_SIZE = 52          # rendered px of each logo
GAP = 28                # px between logos
ROW_H = 84              # height of the strip
PADDING = 20            # px padding left/right of the row
DURATION = 52           # seconds for one full sweep (right-to-left, then back)


def svg_body(path: pathlib.Path) -> tuple[str, float, float]:
    """Return (inner markup, width, height) of an SVG file."""
    text = path.read_text(errors="replace")
    m = re.search(r"<svg\b[^>]*>", text, re.S)
    if not m:
        raise ValueError(f"{path} is not an SVG")
    open_tag = m.group(0)
    inner = text[m.end():]
    inner = re.sub(r"</svg\s*>\s*$", "", inner, flags=re.S)

    # Many brand icons put their single fill on the root <svg> element.
    # Carry it down onto the paths so inlining does not lose the colour.
    root_fill = re.search(r'\sfill="([^"]+)"', open_tag)
    if root_fill and root_fill.group(1).lower() not in ("none",):
        inner = re.sub(r"<path\b", f'<path fill="{root_fill.group(1)}" ', inner)

    vb = re.search(r'viewBox="([\d.\s\-e]+)"', open_tag)
    if vb:
        parts = [float(x) for x in re.split(r"[,\s]+", vb.group(1).strip())]
        w, h = parts[2], parts[3]
    else:
        w = float(re.search(r'width="([\d.]+)', open_tag).group(1))
        h = float(re.search(r'height="([\d.]+)', open_tag).group(1))

    return inner, w, h


def recolour(inner: str, colour: str) -> str:
    """Replace near-black fills and currentColor with a light colour."""
    inner = re.sub(r'fill="currentColor"', f'fill="{colour}"', inner)
    inner = re.sub(r'fill="#000000"', f'fill="{colour}"', inner)
    inner = re.sub(r'fill="#000"', f'fill="{colour}"', inner)
    inner = re.sub(r'fill="black"', f'fill="{colour}"', inner)
    inner = re.sub(r'stroke="currentColor"', f'stroke="{colour}"', inner)
    # Also recolour a couple of specific brand hexes that are near-black.
    for dark in ("#181717", "#013243", "#150458", "#003B57", "#191919"):
        inner = inner.replace(f'fill="{dark}"', f'fill="{colour}"')
    return inner


def build() -> str:
    items: list[str] = []
    x = float(PADDING)
    for filename, label in SEQUENCE:
        path = TOOLS / filename
        inner, w, h = svg_body(path)
        inner = recolour(inner, DARK_FILLS.get(path.stem, "#c9d1d9"))

        # Scale the source viewBox into a LOGO_SIZE square centred on its own
        # aspect ratio, then place it.
        if w / h > 2.0:          # wide wordmark: scale by height
            scale = (LOGO_SIZE * 0.78) / h
            dw, dh = w * scale, h * scale
            dx = x + (LOGO_SIZE - dw) / 2
            dy = (ROW_H - dh) / 2
        else:                    # square icon: scale to the tile
            scale = LOGO_SIZE / max(w, h)
            dw, dh = w * scale, h * scale
            dx = x + (LOGO_SIZE - dw) / 2
            dy = (ROW_H - dh) / 2
        items.append(
            f'    <g transform="translate({dx:.2f},{dy:.2f}) scale({scale:.5f})" '
            f'aria-label="{label}"><title>{label}</title>{inner}</g>'
        )
        x += LOGO_SIZE + GAP

    strip_width = x - GAP + PADDING
    full_width = strip_width * 2

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{full_width:.0f}" height="{ROW_H}" viewBox="0 0 {full_width:.0f} {ROW_H}"
     role="img" aria-label="Tools: {', '.join(label for _, label in SEQUENCE)}">
  <defs>
    <clipPath id="mq-window">
      <rect x="0" y="0" width="{full_width:.0f}" height="{ROW_H}"/>
    </clipPath>
  </defs>
  <g clip-path="url(#mq-window)">
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; -{strip_width:.2f} 0; 0 0" keyTimes="0;0.5;1"
        dur="{DURATION}s" calcMode="spline"
        keySplines="0.45 0 0.55 1; 0.45 0 0.55 1" repeatCount="indefinite"/>
{chr(10).join(items)}
{chr(10).join(items)}
    </g>
  </g>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build())
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
