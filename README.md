# 🔬 Research Copilot

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://research-copilot-9f8z5nrkxaohvdbsbx43m4.streamlit.app/)

> **Live demo:** https://research-copilot-9f8z5nrkxaohvdbsbx43m4.streamlit.app/

---

## 📖 How It Works

Enter any research topic and Research Copilot automatically runs a 7-agent AI pipeline:

1. **Planner** breaks your topic into focused research questions
2. **Search Agent** queries DuckDuckGo for each question and collects source URLs
3. **Reader Agent** scrapes the top sources and extracts clean content
4. **Verifier Agent** cross-validates facts across sources and assigns confidence levels
5. **Writer Agent** generates a structured report with citations using Llama 3.3 70B
6. **Critic Agent** evaluates report quality and identifies gaps
7. **Revision Agent** improves the report using the critic's feedback

The final report is available to read in-app and download as Markdown — all in one click.

---

## 🎯 What It Does

Research Copilot takes any topic and runs a full multi-agent pipeline to produce a
structured, verified research report — completely automatically.

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────────────┐
│  Planner Agent  │  ← Decomposes topic into 5–10 research questions
└────────┬────────┘
         │
    ▼ (for each subtopic)
┌─────────────────┐
│  Search Agent   │  ← DuckDuckGo search · Multi-source · Deduplication
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Reader Agent   │  ← BeautifulSoup scraper · HTML cleaning · Summarisation
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Verifier Agent  │  ← Cross-source validation · Confidence scoring
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Writer Agent   │  ← Structured report with citations (Llama 3.3 70B)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Critic Agent   │  ← Quality scoring · Gap detection
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Revision Agent  │  ← Report improvement using critic feedback
└────────┬────────┘
         │
         ▼
   Final Report (.md)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **LLM** | Groq API · Llama 3.3 70B Versatile · Llama 3.1 8B Instant |
| **Agent Framework** | LangChain · LangChain-Groq |
| **Search** | DuckDuckGo Search (ddgs) |
| **Scraping** | BeautifulSoup4 · Requests |
| **Resilience** | Tenacity (retry with exponential backoff) |
| **Frontend** | Streamlit |
| **Deployment** | Streamlit Cloud |
| **Version Control** | GitHub |

---

## ✨ Key Features

- **Task Decomposition** — Planner breaks any topic into focused research questions
- **Multi-Source Retrieval** — Searches and scrapes 3–5 high-quality sources per subtopic
- **Source Prioritisation** — Prefers `.gov`, `.edu`, `arxiv.org`, `ieee.org`, and academic sources
- **Cross-Source Verification** — Verifier agent assigns confidence levels to every claim
- **Self-Reflection Loop** — Critic reviews report quality; Revision agent addresses weaknesses
- **Rate-Limit Resilience** — Automatic retry with exponential backoff for Groq API limits
- **Fallback Model** — Switches to Llama 3.1 8B if 70B quota is exhausted
- **Download Reports** — Export final report or full research package as Markdown

---

## 🚀 Quickstart (Local)

### 1. Clone the repository

```bash
git clone https://github.com/akashb1504/Research-Copilot.git
cd Research-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your API key

```bash
cp .env.example .env
# Open .env and paste your GROQ_API_KEY
```

### 5. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.
