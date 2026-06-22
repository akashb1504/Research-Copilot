# 🔬 Research Copilot

> A production-quality, 7-agent AI research assistant built with LangChain and Groq Llama 3.3 70B.
> Deployed on Streamlit Cloud — free, live, and accessible from any browser.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app.streamlit.app)

---

## 🎯 What It Does

Research Copilot takes any topic and runs a full multi-agent pipeline to produce a
structured, verified research report — completely automatically.

**Example input:** `"AI Agents in Healthcare"`

**Output:** A full research report with executive summary, major findings with source
citations, technical analysis, industry impact, challenges, future outlook, and references.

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
git clone https://github.com/your-username/research-copilot.git
cd research-copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS / Linux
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

Get a free Groq API key at: https://console.groq.com

### 5. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## ☁️ Deploy to Streamlit Cloud (Free)

1. **Fork or push** this repo to your GitHub account (public repo)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **New app** → select your repo → set `app.py` as the entry point
4. Open **Advanced settings → Secrets** and add:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

5. Click **Deploy** — your app will be live in ~2 minutes

---

## 📁 Project Structure

```
research-copilot/
│
├── app.py                    # Streamlit UI (main entry point)
├── config.py                 # LLM configuration (Groq models)
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variable template
│
├── agents/
│   ├── planner_agent.py      # Topic → research plan
│   ├── search_agent.py       # DuckDuckGo search agent
│   ├── reader_agent.py       # URL scraping + summarisation
│   ├── verifier_agent.py     # Cross-source fact verification
│   ├── writer_agent.py       # Structured report generation
│   ├── critic_agent.py       # Report quality evaluation
│   └── revision_agent.py     # Report improvement
│
├── tools/
│   ├── search_tool.py        # DuckDuckGo search LangChain tool
│   └── scraper_tool.py       # BeautifulSoup scraper LangChain tool
│
├── pipeline/
│   └── research_pipeline.py  # Full 7-stage pipeline orchestrator
│
├── models/
│   └── state.py              # ResearchState dataclass (shared memory)
│
└── memory/
    └── memory_manager.py     # In-session state management
```

---

## 🌱 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | ✅ Yes | Groq API key (free at console.groq.com) |

---

## 🔮 Future Improvements

- [ ] PDF and DOCX export
- [ ] Persistent session history (database)
- [ ] Custom research depth settings (fast / deep mode)
- [ ] Multi-language report generation
- [ ] Citation formatting (APA / MLA / IEEE)
- [ ] Research comparison across multiple topics

---

## 📄 License

MIT License — free to use, modify, and deploy.

---

## 👤 Author

Built as a resume-quality GenAI engineering project demonstrating:
- Multi-agent orchestration with LangChain
- LLM integration with Groq (Llama 3.3 70B)
- Agentic planning, tool use, and self-reflection
- Production deployment on Streamlit Cloud
