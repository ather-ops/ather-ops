#!/usr/bin/env python3
"""Audit the profile README against the resume and the requested constraints."""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "repo" / "README.md"

text = README.read_text()

print("=" * 68)
print("STRUCTURAL CHECKS")
print("=" * 68)

emojis = [c for c in text if ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF]
print(f"emoji characters           : {len(emojis)}  {sorted(set(emojis))}")
img_tags = re.findall(r"!\[[^\]]*\]\([^)]+\)", text)
print(f"markdown images            : {len(img_tags)}")
html_tags = re.findall(r"<[a-zA-Z][^>]*>", text)
print(f"raw HTML tags              : {len(html_tags)}  {sorted(set(html_tags))}")
print(f"badge services (shields)   : {text.count('img.shields.io')}")
print(f"capsule-render / typing-svg: {text.count('capsule-render') + text.count('readme-typing-svg')}")

print()
print("=" * 68)
print("REQUESTED ITEMS")
print("=" * 68)

required = {
    "Title 'AI Engineer'": "AI Engineer" in text,
    "Title 'SDE I'": "SDE I" in text,
    "Old title removed ('AI/ML Engineer' as heading)": "# AI/ML Engineer" not in text and "**AI/ML Engineer" not in text,
    "Startup experience section": "## Experience in a Startup" in text,
    "Somnagentics named": "Somnagentics" in text,
    "Tools section": "## Tools" in text,
    "Tools marquee asset": "assets/tools-marquee.svg" in text,
    "15+ repositories": "15+ repositories" in text,
    "2k+ contributions": "2k+ contributions" in text,
    "Photo omitted from README (per choice)": "my-photo" not in text and "photo-reveal" not in text,
}

for name, ok in required.items():
    print(f"  {'PASS' if ok else 'FAIL'}  {name}")

print()
print("=" * 68)
print("RESUME FACTS")
print("=" * 68)

facts = {
    "AI automation startup founder": "AI automation startup" in text,
    "PostgreSQL / Supabase / SQLite": all(k in text for k in ("PostgreSQL", "Supabase", "SQLite")),
    "n8n workflow automation": "n8n" in text,
    "Vercel deploy + production debug": "Deploy on Vercel, debug production issues" in text,
    "SaaS / subscription models": "subscription models" in text,
    "PayPal Copilot": "PayPal Copilot" in text,
    "5 tool rounds": "up to 5 tool rounds" in text,
    "3-tool allowlist": "3-tool allowlist" in text,
    "all-MiniLM-L6-v2": "all-MiniLM-L6-v2" in text,
    "20-question retrieval test set": "20-question labelled retrieval test set" in text,
    "5 pytest tests": "5 pytest tests" in text,
    "Amazn AI": "Amazn AI" in text,
    "2-step fast agent": "2-step fast agent" in text,
    "10-step agent": "10-step agent" in text,
    "3 retries + 60s timeout": "3 retries and a 60-second timeout" in text,
    "1,465 products": "1,465 products" in text,
    "476 chunks": "476 chunks" in text,
    "134-page knowledge base": "134-page support knowledge base" in text,
    "prompt guardrails": "prompt guardrails" in text,
    "Xpect AI": "Xpect AI" in text,
    "8,807 Netflix titles": "8,807 Netflix titles" in text,
    "384-dimensional embeddings": "384-dimensional embeddings" in text,
    "15 days solo": "Shipped v1 solo in 15 days" in text,
    "ChromaDB/NLTK -> FAISS": "replacing ChromaDB and NLTK with FAISS" in text,
    "Gemini 2.5 Flash -> Groq": "Gemini 2.5 Flash to Groq" in text,
    "gpt-oss-20b": "openai/gpt-oss-20b" in text,
    "Recommendation system in progress": "recommendation system on top of semantic search" in text,
    "Linear/logistic reg, KNN, NB, SVM": all(k in text for k in ("linear and logistic regression", "KNN", "Naive Bayes", "SVM")),
    "Ridge/Lasso without sklearn": "without scikit-learn" in text,
    "Ridge R2 0.9767": "0.9767" in text,
    "Lasso 0.9695 vs 0.9751": "0.9695 vs 0.9751" in text,
    "Decision trees + random forest": "entropy-based decision trees" in text and "random forest" in text,
    "Titanic 178 held-out rows": "178 held-out rows" in text,
    "80.3% / 80.9%": "80.3%" in text and "80.9%" in text,
    "Cafe sales 10,000 transactions": "10,000 transactions" in text,
    "IQR removal and capping": "IQR removal and capping" in text,
    "Salad led revenue / Juice units": "Salad led revenue although Juice sold more units" in text,
    "40% of sales lacked location": "40% of sales lacked a location" in text,
    "Amazon ML Summer School top 23%": "top 23% of 134,421 applicants" in text,
    "Since AI Hackathon Turku": "Turku, Finland" in text,
    "15 company challenges": "15 company challenges" in text,
    "LeetCode 150+": "150+ problems solved" in text,
    "HF Agents Course": "Hugging Face Agents Course" in text,
    "Tata Group via Forage": "Tata Group via Forage" in text,
    "LlamaIndex in skills": "LlamaIndex" in text,
    "LiteLLM in skills": "LiteLLM" in text,
    "Resend / Brevo in skills": "Resend" in text and "Brevo" in text,
    "gspread in skills": "gspread" in text,
    "Currently learning Docker/AWS/PyTorch": "Docker, AWS, PyTorch" in text,
}

failed = []
for name, ok in facts.items():
    print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    if not ok:
        failed.append(name)

print()
print("=" * 68)
print("REMOVED / EXCLUDED")
print("=" * 68)

excluded = {
    "Phone number absent": "91031" not in text and "07882" not in text,
    "Degree / BCA absent": "BCA" not in text and "Lovely Professional" not in text,
    "Education section absent": "## Education" not in text,
    "Class X / XII scores absent": "Class X" not in text and "Class XII" not in text,
    "LangChain absent": "LangChain" not in text and "langchain" not in text,
    "'AI/ML Intern Candidate' absent": "AI/ML Intern Candidate" not in text,
    "'GenAI Engineer (Fresher)' absent": "GenAI Engineer (Fresher)" not in text,
    "917 contributions absent": "917" not in text,
    "Fake 'fresher' claim absent": "fresher" not in text.lower(),
}
for name, ok in excluded.items():
    print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    if not ok:
        failed.append(name)

print()
print("=" * 68)
links = re.findall(r"https?://[^\s)<>\"]+", text)
print(f"LINKS ({len(links)}):")
for link in sorted(set(links)):
    print("  " + link)
print("=" * 68)

print(f"required items failed: {sum(1 for v in required.values() if not v)}")
print(f"resume facts failed  : {len(failed)}")
if failed:
    for f in failed:
        print("   ! " + f)
sys.exit(1 if failed else 0)
