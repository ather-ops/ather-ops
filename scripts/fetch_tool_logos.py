#!/usr/bin/env python3
"""Download the tool logos used by the profile README's Tools section.

Logos are stored in ``assets/tools/`` so the README renders them from the
repository itself instead of hotlinking third-party CDNs (which rate-limit
and change without notice).
"""

from __future__ import annotations

import pathlib
import sys

import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "tools"

# slug -> (source url, display name)
LOGOS: dict[str, tuple[str, str]] = {
    "python": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg", "Python"),
    "numpy": ("https://cdn.simpleicons.org/numpy/013243", "NumPy"),
    "pandas": ("https://cdn.simpleicons.org/pandas/150458", "pandas"),
    "scikit-learn": ("https://cdn.simpleicons.org/scikitlearn/F7931E", "scikit-learn"),
    "scipy": ("https://cdn.simpleicons.org/scipy/8CAAE6", "SciPy"),
    "matplotlib": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/matplotlib/matplotlib-original.svg", "Matplotlib"),
    "jupyter": ("https://cdn.simpleicons.org/jupyter/F37626", "Jupyter"),
    "sqlalchemy": ("https://cdn.simpleicons.org/sqlalchemy/D71F00", "SQLAlchemy"),
    "postgresql": ("https://cdn.simpleicons.org/postgresql/4169E1", "PostgreSQL"),
    "sqlite": ("https://cdn.simpleicons.org/sqlite/003B57", "SQLite"),
    "faiss": ("https://cdn.simpleicons.org/faiss/4169E1", "FAISS"),
    "pytorch": ("https://cdn.simpleicons.org/pytorch/EE4C2C", "PyTorch"),
    "tensorflow": ("https://cdn.simpleicons.org/tensorflow/FF6F00", "TensorFlow"),
    "docker": ("https://cdn.simpleicons.org/docker/2496ED", "Docker"),
    "amazon-web-services": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/amazonwebservices/amazonwebservices-original.svg", "AWS"),
    "google-cloud": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/googlecloud/googlecloud-original.svg", "Google Cloud"),
    "fastapi": ("https://cdn.simpleicons.org/fastapi/009688", "FastAPI"),
    "streamlit": ("https://cdn.simpleicons.org/streamlit/FF4B4B", "Streamlit"),
    "gradio": ("https://cdn.simpleicons.org/gradio/FFD21E", "Gradio"),
    "vercel": ("https://cdn.simpleicons.org/vercel/000000", "Vercel"),
    "supabase": ("https://cdn.simpleicons.org/supabase/3FCF8E", "Supabase"),
    "n8n": ("https://cdn.simpleicons.org/n8n/EA4B71", "n8n"),
    "huggingface": ("https://cdn.simpleicons.org/huggingface/FFD21E", "Hugging Face"),
    "openai": ("https://cdn.simpleicons.org/openai/412991", "OpenAI"),
    "anthropic": ("https://cdn.simpleicons.org/anthropic/191919", "Anthropic"),
    "googlegemini": ("https://cdn.simpleicons.org/googlegemini/8E75B2", "Gemini"),
    "groq": ("https://groq.com/favicon.svg", "Groq"),
    "google-sheets": ("https://cdn.simpleicons.org/googlesheets/34A853", "Google Sheets"),
    "pytest": ("https://cdn.simpleicons.org/pytest/0A9EDC", "pytest"),
    "git": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg", "Git"),
    "github": ("https://cdn.simpleicons.org/github/181717", "GitHub"),
    "vscode": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/vscode/vscode-original.svg", "VS Code"),
    "linkedin": ("https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/linkedin/linkedin-original.svg", "LinkedIn"),
    "gmail": ("https://cdn.simpleicons.org/gmail/EA4335", "Gmail"),
    "leetcode": ("https://cdn.simpleicons.org/leetcode/FFA116", "LeetCode"),
    "kaggle": ("https://cdn.simpleicons.org/kaggle/20BEFF", "Kaggle"),
    "react": ("https://cdn.simpleicons.org/react/61DAFB", "React"),
    "nodejs": ("https://cdn.simpleicons.org/nodedotjs/5FA04E", "Node.js"),
    "typescript": ("https://cdn.simpleicons.org/typescript/3178C6", "TypeScript"),
    "tailwindcss": ("https://cdn.simpleicons.org/tailwindcss/06B6D4", "Tailwind CSS"),
    "figma": ("https://cdn.simpleicons.org/figma/F24E1E", "Figma"),
}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    for slug, (url, name) in LOGOS.items():
        target = OUT / f"{slug}.svg"
        try:
            resp = requests.get(url, timeout=30)
            if resp.status_code != 200 or not resp.content:
                failures.append(f"{name} ({url}) -> HTTP {resp.status_code}")
                continue
            body = resp.content
            if b"<svg" not in body[:2000]:
                failures.append(f"{name} ({url}) -> not an SVG")
                continue
            target.write_bytes(body)
            print(f"ok    {name:20} {len(body):>7} bytes -> {target.name}")
        except Exception as exc:  # pragma: no cover - network flakiness
            failures.append(f"{name} ({url}) -> {exc}")
    if failures:
        print("\nFAILURES:", file=sys.stderr)
        for line in failures:
            print("  " + line, file=sys.stderr)
        return 1
    print(f"\n{len(LOGOS)} logos downloaded to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
