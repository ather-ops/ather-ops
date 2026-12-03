<!-- Ather Assadullah Peer (ather-ops) — profile README -->
<!-- Plain text only: no images, no animation, no emoji. -->

# Ather Assadullah Peer

**GenAI Engineer (Fresher) · AI/ML Intern Candidate · RAG and Agentic AI**

Self-taught GenAI engineer (fresher) who builds and deploys RAG and agentic AI applications. Three live apps: PayPal Copilot, Amazn AI and Xpect AI. Core ML algorithms implemented from scratch in NumPy. Seeking an AI/ML or GenAI internship in India.

**Contact**

- Email: peerather07@gmail.com
- GitHub: github.com/ather-ops
- LinkedIn: linkedin.com/in/ather-assadullah-164492301
- LeetCode: leetcode.com/u/vidTNi3J3b
- Portfolio: portfolio-two-pink-24.vercel.app

---

## Skills

**Languages:** Python, SQL, C, C++

**GenAI and LLM:** RAG, FAISS, SentenceTransformers, embeddings, semantic search, prompt design, Groq API (LiteLLM), Gemini API, ChromaDB

**Agents:** smolagents (CodeAgent), Groq function calling, tool calling, multi-tool orchestration, ReAct

**Backend and APIs:** FastAPI, REST APIs (PayPal Sandbox, OAuth), Streamlit, Google Sheets API, pytest, Git and GitHub

**ML and data:** scikit-learn, regression, KNN, Naive Bayes, SVM, Ridge and Lasso, decision trees, random forest, gradient boosting, cross-validation, ROC-AUC, Pandas, NumPy, Matplotlib, Seaborn, EDA, SQL (SQLite)

**Currently learning:** Docker, AWS, PyTorch

---

## Projects

### PayPal Copilot: Merchant Dispute Analysis Agent — Deployed

Live: https://paypal-copilot-agenta.streamlit.app
Code: https://github.com/ather-ops/paypal-copilot
Stack: Python, Groq function calling, FAISS, SentenceTransformers, PayPal REST API (Sandbox), Streamlit, pytest

- Built an AI agent that analyses PayPal merchant disputes: it pulls disputes from the PayPal Sandbox REST API (OAuth with access-token caching and error handling), retrieves policy guidance, and returns one of five structured recommendations (FIGHT, REFUND, OFFER, GATHER_MORE_EVIDENCE, ESCALATE) for human review.
- Wrote a custom agent loop on Groq function calling (temperature 0.1, up to 5 tool rounds) with an explicit 3-tool allowlist (policy search, list disputes, dispute details), so the model cannot execute arbitrary code.
- Built the policy RAG tool on FAISS with all-MiniLM-L6-v2 embeddings over a PayPal dispute knowledge base; wrote a 20-question labelled retrieval test set (pass means the expected policy entry is in the top 3) with out-of-scope checks, and 5 pytest tests for auth, disputes, dispute details, policy search and the agent.

### Amazn AI: Multi-Tool Agentic Assistant — Deployed

Live: https://amazn-agentic-ai.streamlit.app
Code: https://github.com/ather-ops/retail-support-agent
Stack: Python, smolagents, FAISS, SentenceTransformers, Groq (LiteLLM), Google Sheets API, PyMuPDF, Streamlit

- Built a multi-tool agent that routes each request to a product search tool, a support knowledge base tool or a live order lookup tool, and combines several tools in one answer (for example order status plus return policy).
- Designed adaptive execution: a 2-step fast agent handles simple requests and falls back to a 10-step agent on failure; model calls use 3 retries and a 60-second timeout.
- Built two independent RAG pipelines with separate FAISS indexes: 1,465 products, and 476 chunks (PyMuPDF) from a 134-page Amazon-style support knowledge base; top-5 cosine retrieval.
- Added prompt guardrails (no invented details, say when context is insufficient) and a read-only Google Sheets order tool with credentials in environment secrets.

### Xpect AI: Semantic Movie Search with RAG — Deployed (v1); recommendation system in development

Live: https://x-ai-test.streamlit.app
Code: https://github.com/ather-ops/Xpect-AI
Stack: Python, FAISS, SentenceTransformers, Groq (openai/gpt-oss-20b), Streamlit

- Built an end-to-end RAG pipeline over 8,807 Netflix titles: data cleaning and EDA, 384-dimensional embeddings, FAISS exact search, top-5 retrieval, and a system prompt that restricts answers to the retrieved context. Shipped solo in 15 days.
- Rebuilt the retrieval layer from scratch, replacing ChromaDB and NLTK with FAISS and lightweight Python preprocessing, and moved generation from Gemini 2.5 Flash to Groq (openai/gpt-oss-20b), chosen for inference speed.
- Currently building: a full Netflix-style movie recommendation system on top of the semantic search (in development).

### Atlas Agent: Autonomous AI Assistant — In development

Code: https://github.com/ather-ops/atlas-agent
Stack: Python, smolagents, Hugging Face Inference API, Gradio, OpenWeather API

- Built a smolagents agent that plans and selects tools; working tools are date and time, system information and live weather behind a Gradio interface. More tools are being added (in development); RAG memory and multi-agent orchestration are planned.

### ML Algorithms from Scratch — Complete

Code: https://github.com/ather-ops/Supervised-ML-from-scratch
Stack: Python, NumPy, Pandas, Matplotlib

- Implemented linear regression, logistic regression, KNN, Naive Bayes, SVM, Ridge and Lasso with gradient descent, plus ROC-AUC, confusion-matrix metrics and cross-validation, without scikit-learn.
- Checked Ridge and Lasso against scikit-learn on the same split: Ridge matches exactly (MSE 0.4598, R2 0.9767); Lasso is close (R2 0.9695 vs 0.9751).

### Decision Tree and Random Forest from Scratch — Complete

Code: https://github.com/ather-ops/decision-trees-forest
Stack: Python, NumPy, scikit-learn

- Built entropy-based decision trees and a bagged random forest (bootstrap sampling, out-of-bag score), with scikit-learn and gradient boosting counterparts for comparison.
- On Titanic (seed 42, 178 held-out rows): decision tree 80.3% and random forest 80.9% test accuracy; out-of-bag score 82.2%.

### Spam Detection: Decision Threshold Tuning — Complete

Code: https://github.com/ather-ops/Supervised-ML-with-Scikit-Learn
Stack: Python, scikit-learn, Pandas, Matplotlib

- Logistic regression classifier after EDA, imputation, outlier handling, binning and one-hot encoding; tuned the decision threshold with confusion matrices to cut missed spam (false negatives) from 70+ to 11 at 0.65.

### Rain Predictor — Deployed

Live: https://rain-predictor-app.streamlit.app
Code: https://github.com/ather-ops/Rain-Predictor-App
Stack: Python, scikit-learn, Pandas, Streamlit

- Logistic regression on 547 records: mean imputation, binning and one-hot encoding (6 raw columns to 19 features), standard scaling. Test accuracy 61.8% on 165 held-out rows, against a 53.9% majority-class baseline.

### Customer Churn Predictor — Deployed

Live: https://customer-churn-predictor-v2.streamlit.app
Code: https://github.com/ather-ops/Customer-churn-predictor
Stack: Python, scikit-learn, Pandas, joblib, Streamlit

- Logistic regression churn pipeline (one-hot encoding, scaling, ROC-AUC, tuned threshold); saved model, scaler and training columns with joblib so inference matches training; batch prediction in Streamlit.

### Cafe Sales Analysis: Data Cleaning and EDA — Complete

Code: https://github.com/ather-ops/Supervised-ML-from-scratch (Cafe-Sales-Analysis.ipynb)
Stack: Python, Pandas, NumPy, Matplotlib, Seaborn

- Cleaned a dirty 10,000-transaction dataset (missing values, error placeholders, type fixes), engineered day, item, price and size categories, and treated outliers with IQR removal and capping.
- EDA across items, locations, payments and time: Salad led revenue despite Juice selling more, weekdays out-earned weekends (Rs 64,897 vs 24,346), and about 40% of sales had no location.

### Hospital Management SQL — Complete

Live: https://hospital-management--agent.streamlit.app
Code: https://github.com/ather-ops/Hospital-Management-SQL
Stack: SQL, SQLite, CSV reporting

- Designed a relational database (patients, doctors, appointments, treatments, billing) in SQLite with multi-table analytical SQL (joins, aggregations, grouping) and CSV reports.

### PulseMesh: Async API Intelligence Engine — Deployed

Live: https://pulsh-mesh.streamlit.app
Code: https://github.com/ather-ops/pulsemesh
Stack: Python, asyncio, aiohttp, Pandas, Streamlit

- Concurrent data-aggregation engine that fans out across multiple real-world APIs in parallel, normalizes the responses, and surfaces structured intelligence in a single Streamlit dashboard.

---

## Achievements

- Amazon ML Summer School 2026: top 23% of 1,34,421 applicants at CV and SOP screening; invited to the selection test.
- Since AI Hackathon 2026 (Turku, Finland, 6-8 Nov 2026): accepted to a 72-hour in-person event with 15 company challenges.
- LeetCode: 150+ problems solved.
- GitHub: 917 contributions in the last year.

---

## Certifications

- Hugging Face Agents Course: completed (smolagents, ReAct, tool use, multi-agent systems).
- GenAI Powered Data Analytics Job Simulation, Tata Group via Forage (May-Jun 2026): EDA and risk profiling, delinquency prediction with AI, collections strategy.

---

## Education

Bachelor of Computer Applications (BCA), Lovely Professional University, 2026 - expected 2029

Class XII (Science: PCM and Biology), 2025: 80% | Class X: 80%
