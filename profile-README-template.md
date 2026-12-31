# Profile README template

Source of truth for the profile README at
<https://github.com/ather-ops/ather-ops>. `README.md` is generated from the
content below, so keep the two in sync.

Regenerate the tools marquee after changing `assets/tools/`:

```bash
python scripts/fetch_tool_logos.py     # refresh the brand SVGs
python scripts/make_tools_marquee.py    # rebuild assets/tools-marquee.svg
```

---

# Ather Assadullah

**AI Engineer · SDE I**

AI/ML Engineer and founder of **Somnagentics**, an AI automation startup. Builds and deploys RAG and agentic AI applications in Python across backend APIs, databases, workflow automation and production debugging. Live projects: PayPal Copilot, Amazn AI and Xpect AI. Core ML algorithms implemented from scratch in NumPy.

**Contact:** [peerather07@gmail.com](mailto:peerather07@gmail.com) · [LinkedIn](https://linkedin.com/in/ather-assadullah-164492301) · [GitHub](https://github.com/ather-ops) · [LeetCode](https://leetcode.com/u/vidTNi3J3b) · [Portfolio](https://portfolio-two-pink-24.vercel.app) · [Somnagentics](https://somnagentics.vercel.app)

---

## Experience in a Startup

**Founder & AI Engineer · Somnagentics** — AI automation startup

Built an AI automation startup from scratch, owning product planning, technical architecture and engineering decisions across the development lifecycle.

- Develop AI-powered applications with LLM integrations, backed by REST APIs and third-party services.
- Design, integrate and manage databases using PostgreSQL, Supabase and SQLite.
- Automate workflows with n8n and API integrations, including scheduling, email delivery and notifications.
- Deploy on Vercel, debug production issues and maintain applications and supporting cloud infrastructure.
- Apply knowledge of SaaS architecture, multi-user applications and subscription models to product planning.

---

## Tools

<p align="center">
  <img src="assets/tools-marquee.svg" alt="Python, NumPy, pandas, SciPy, scikit-learn, Matplotlib, Jupyter, PyTorch, TensorFlow, FAISS, Meta AI, Qdrant, Milvus, Hugging Face, Anthropic, Gemini, Groq, FastAPI, Streamlit, Gradio, Docker, AWS, Google Cloud, Vercel, Supabase, PostgreSQL, SQLite, SQLAlchemy, Google Sheets, n8n, pytest, Git, GitHub, VS Code, LinkedIn, Gmail, LeetCode, Kaggle, React, Node.js, TypeScript, Tailwind CSS, Figma" />
</p>

---

## Skills

**Programming:** Python, SQL, C, C++

**Machine Learning:** scikit-learn, supervised learning, regression, classification, neural networks, model evaluation, Pandas, NumPy

**Generative AI and LLMs:** RAG, LlamaIndex, FAISS, ChromaDB, Sentence Transformers, embeddings, semantic search, prompt engineering, Groq API, LiteLLM, Gemini API, Hugging Face

**AI Agents:** smolagents, CodeAgent, tool calling, function calling, ReAct, agent orchestration

**Backend and APIs:** FastAPI, REST APIs, API integration

**Databases and data stores:** PostgreSQL, Supabase, SQLite, ChromaDB, FAISS, Google Sheets API, gspread

**Workflow automation:** n8n, scheduled workflows, API integrations, email automation

**Tools and deployment:** Git, GitHub, Streamlit, Vercel, Resend, Brevo, pytest, VS Code

**Currently learning:** Docker, AWS, PyTorch

---

## Projects

### PayPal Copilot: Merchant Dispute Analysis Agent — Deployed

Live: https://paypal-copilot-agenta.streamlit.app
Code: https://github.com/ather-ops/paypal-copilot
Stack: Python, Groq function calling, FAISS, Sentence Transformers, PayPal REST API (Sandbox), Streamlit, pytest

- Built an agent that retrieves Sandbox disputes (OAuth, token caching, error handling) and policy guidance, then returns one of five structured recommendations for human review.
- Wrote a custom agent loop (up to 5 tool rounds) restricted to a 3-tool allowlist, preventing arbitrary code execution by the model.
- Implemented policy retrieval with FAISS and all-MiniLM-L6-v2; created a 20-question labelled retrieval test set with out-of-scope checks, plus 5 pytest tests.

### Amazn AI: Multi-Tool Agentic Assistant — Deployed

Live: https://amazn-agentic-ai.streamlit.app
Code: https://github.com/ather-ops/Amazn-AI
Stack: Python, smolagents, FAISS, Sentence Transformers, Groq (LiteLLM), Google Sheets API, PyMuPDF, Streamlit

- Built an agent that routes and combines product search, support knowledge-base and order-lookup tools.
- Designed a 2-step fast agent with fallback to a 10-step agent; added 3 retries and a 60-second timeout.
- Built separate FAISS indexes for 1,465 products and 476 chunks from a 134-page support knowledge base.
- Added prompt guardrails against invented details and a read-only order tool with credentials held in secrets.

### Xpect AI: Semantic Movie Search with RAG — Deployed (v1); recommendation system in development

Live: https://x-ai-test.streamlit.app
Code: https://github.com/ather-ops/Xpect-AI
Stack: Python, FAISS, Sentence Transformers, Groq (openai/gpt-oss-20b), Streamlit

- Shipped v1 solo in 15 days: a RAG pipeline over 8,807 Netflix titles with data cleaning, 384-dimensional embeddings, exact FAISS search and context-restricted answers.
- Rebuilt retrieval, replacing ChromaDB and NLTK with FAISS and lightweight preprocessing; moved generation from Gemini 2.5 Flash to Groq for inference speed.
- Developing a movie recommendation system on top of semantic search (in progress).

### ML Algorithms from Scratch — Complete

Code: https://github.com/ather-ops/Supervised-ML-from-scratch
Stack: Python, NumPy, Pandas, Matplotlib

- Implemented linear and logistic regression, KNN, Naive Bayes, SVM, Ridge and Lasso with gradient descent, plus ROC-AUC, confusion-matrix metrics and cross-validation, without scikit-learn.
- Validated against scikit-learn on the same split: Ridge matched (R2 0.9767); Lasso was close (0.9695 vs 0.9751).

### Decision Tree and Random Forest from Scratch — Complete

Code: https://github.com/ather-ops/decision-trees-forest
Stack: Python, NumPy, scikit-learn

- Built entropy-based decision trees and a bagged random forest (bootstrap sampling, out-of-bag score).
- On Titanic (178 held-out rows): decision tree 80.3% and random forest 80.9% test accuracy.

### Cafe Sales Data Analysis — Complete

Code: https://github.com/ather-ops/Supervised-ML-from-scratch/blob/main/Data%20Cleaning%20and%20Preprocessing/Projects/Cafe-Sales-Analysis.ipynb
Stack: Python, Pandas, NumPy, Matplotlib, Seaborn

- Cleaned 10,000 transactions: handled missing values and error placeholders, fixed types, engineered categories and treated outliers with IQR removal and capping.
- Analysed and visualised sales trends across products, locations, payment methods and time.
- Found that Salad led revenue although Juice sold more units, and that about 40% of sales lacked a location.

---

## Achievements

- Amazon ML Summer School 2026: top 23% of 134,421 applicants at CV and SOP screening; invited to the selection test.
- Since AI Hackathon 2026 (Turku, Finland, 6-8 Nov 2026): accepted to a 72-hour in-person event with 15 company challenges.
- LeetCode: 150+ problems solved.
- GitHub: 15+ repositories, 2k+ contributions.

---

## Certifications

- Hugging Face Agents Course: completed (smolagents, ReAct, tool use, multi-agent systems).
- GenAI Powered Data Analytics Job Simulation, Tata Group via Forage (May-Jun 2026): EDA and risk profiling, delinquency prediction with AI, collections strategy.
