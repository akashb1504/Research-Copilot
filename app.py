import streamlit as st
import time
import re
import os
import sys

# ── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Research Copilot — AI-Powered Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Dark gradient background */
.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    min-height: 100vh;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.04);
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Hero section */
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.2;
    margin-bottom: 0.5rem;
}

.hero-subtitle {
    font-size: 1.1rem;
    color: rgba(255,255,255,0.6);
    margin-bottom: 2rem;
    font-weight: 400;
}

/* Stage cards */
.stage-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
    transition: all 0.3s ease;
}

.stage-card.active {
    border-color: #a78bfa;
    background: rgba(167,139,250,0.1);
    box-shadow: 0 0 20px rgba(167,139,250,0.2);
}

.stage-card.done {
    border-color: #34d399;
    background: rgba(52,211,153,0.08);
}

.stage-label {
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.4);
    margin-bottom: 0.25rem;
}

.stage-name {
    font-size: 1rem;
    font-weight: 600;
    color: rgba(255,255,255,0.9);
}

/* Result panels */
.result-panel {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}

.panel-header {
    font-size: 1rem;
    font-weight: 600;
    color: #a78bfa;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Tag badges */
.tag {
    display: inline-block;
    background: rgba(167,139,250,0.15);
    border: 1px solid rgba(167,139,250,0.3);
    color: #c4b5fd;
    border-radius: 999px;
    padding: 0.2rem 0.75rem;
    font-size: 0.8rem;
    font-weight: 500;
    margin: 0.2rem;
}

/* Source URL list */
.source-url {
    font-size: 0.82rem;
    color: #60a5fa;
    word-break: break-all;
    margin: 0.3rem 0;
}

/* Metric cards */
.metric-row {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}

.metric-card {
    flex: 1;
    min-width: 120px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}

.metric-value {
    font-size: 2rem;
    font-weight: 700;
    color: #a78bfa;
    line-height: 1;
}

.metric-label {
    font-size: 0.75rem;
    color: rgba(255,255,255,0.5);
    margin-top: 0.35rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

/* Download button */
.stDownloadButton > button {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.2s ease !important;
    width: 100%;
}

.stDownloadButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(124,58,237,0.4) !important;
}

/* Primary button */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    padding: 0.65rem 2rem !important;
    transition: all 0.2s ease !important;
    width: 100%;
}

.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(124,58,237,0.4) !important;
}

/* Text input */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: white !important;
    font-size: 1rem !important;
    padding: 0.65rem 1rem !important;
}

.stTextInput > div > div > input:focus {
    border-color: #a78bfa !important;
    box-shadow: 0 0 0 2px rgba(167,139,250,0.2) !important;
}

/* Expander */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.04) !important;
    border-radius: 10px !important;
    color: rgba(255,255,255,0.8) !important;
    font-weight: 600 !important;
}

/* Progress */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #7c3aed, #2563eb) !important;
    border-radius: 999px !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(167,139,250,0.4); border-radius: 3px; }

/* Divider */
hr { border-color: rgba(255,255,255,0.08) !important; }

/* Text colors */
p, li, label { color: rgba(255,255,255,0.8) !important; }
h1, h2, h3 { color: white !important; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style='padding: 1rem 0;'>
        <div style='font-size:1.5rem; font-weight:700; color:white;'>🔬 Research Copilot</div>
        <div style='font-size:0.8rem; color:rgba(255,255,255,0.4); margin-top:0.25rem;'>
            Powered by Groq · Llama 3.3 70B
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("**Pipeline Stages**")

    stages = [
        ("1", "🗺️", "Planner Agent",    "Decomposes topic into research questions"),
        ("2", "🔍", "Search Agent",     "Searches DuckDuckGo for each subtopic"),
        ("3", "📄", "Reader Agent",     "Scrapes & summarises source content"),
        ("4", "✅", "Verifier Agent",   "Cross-validates facts across sources"),
        ("5", "✍️", "Writer Agent",     "Drafts a structured research report"),
        ("6", "🎯", "Critic Agent",     "Scores quality and identifies gaps"),
        ("7", "🔄", "Revision Agent",   "Improves report using critic feedback"),
    ]

    current_stage = st.session_state.get("current_stage", 0)

    for num, icon, name, desc in stages:
        idx = int(num)
        if idx < current_stage:
            css_class = "done"
            prefix = "✓"
        elif idx == current_stage:
            css_class = "active"
            prefix = "▶"
        else:
            css_class = ""
            prefix = num

        st.markdown(f"""
        <div class='stage-card {css_class}'>
            <div class='stage-label'>{prefix}. {name}</div>
            <div style='font-size:0.78rem; color:rgba(255,255,255,0.45);'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style='font-size:0.75rem; color:rgba(255,255,255,0.35); text-align:center;'>
        Built with LangChain · Groq · Streamlit<br>
        Free-tier · Open-source
    </div>
    """, unsafe_allow_html=True)


# ── Hero ──────────────────────────────────────────────────────────────────────

st.markdown("""
<div style='padding: 2rem 0 1rem 0;'>
    <div class='hero-title'>AI Research Copilot</div>
    <div class='hero-subtitle'>— powered by Groq Llama 3.3 70B.</div>
</div>
""", unsafe_allow_html=True)


# ── Input ─────────────────────────────────────────────────────────────────────

col_input, col_btn = st.columns([5, 1])

with col_input:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g.  Large Language Models,  Quantum Computing,  CRISPR Gene Editing …",
        label_visibility="collapsed",
        key="topic_input",
    )

with col_btn:
    run_btn = st.button("🚀 Research", type="primary", key="run_btn")


# ── Example chips ─────────────────────────────────────────────────────────────

st.markdown("""
<div style='margin: 0.5rem 0 1.5rem 0;'>
    <span style='font-size:0.78rem; color:rgba(255,255,255,0.4); margin-right:0.5rem;'>Try:</span>
    <span class='tag'>AI Agents</span>
    <span class='tag'>Quantum Computing</span>
    <span class='tag'>Climate Change Technology</span>
    <span class='tag'>CRISPR Gene Editing</span>
    <span class='tag'>Blockchain in Finance</span>
</div>
""", unsafe_allow_html=True)


# ── Pipeline runner ───────────────────────────────────────────────────────────

def run_pipeline_with_ui(topic: str):
    """Run the research pipeline and render live status, then return state.

    During the run only a progress bar + status label are shown.
    All intermediate details (plan, sources, verified facts, critic feedback)
    are stored on the returned state object and displayed AFTER the report.
    """

    from pipeline.research_pipeline import _invoke_with_retry
    from agents.planner_agent import planner_chain
    from agents.reader_agent import build_reader_agent
    from agents.verifier_agent import verifier_chain
    from agents.writer_agent import writer_chain, writer_chain_fast
    from agents.critic_agent import critic_chain
    from agents.revision_agent import revision_chain
    from agents.search_agent import build_search_agent
    from tools.scraper_tool import scrape_url
    from models.state import ResearchState
    from groq import RateLimitError
    import re, time

    state = ResearchState(topic=topic)
    progress = st.progress(0)
    status   = st.empty()

    # ── Stage 1: Planner ──────────────────────────────────────────────────────

    st.session_state["current_stage"] = 1
    status.markdown("🗺️ **Planner Agent** — decomposing your topic…")
    progress.progress(5)

    plan_raw = _invoke_with_retry(planner_chain, {"topic": topic})
    state.plan = [l.strip() for l in plan_raw.split("\n") if l.strip()]

    progress.progress(15)

    # ── Stage 2: Search ───────────────────────────────────────────────────────

    st.session_state["current_stage"] = 2
    status.markdown("🔍 **Search Agent** — finding sources…")
    progress.progress(20)

    search_agent   = build_search_agent()
    search_results = []

    for item in state.plan[:3]:
        clean_q = re.sub(r"^\d+\.\s*", "", item)
        try:
            result = search_agent({"topic": topic, "question": clean_q})
            search_results.append(result)
            urls = re.findall(r"https?://[^\s`>\"']+", result)
            state.source_urls.extend(urls)
        except Exception:
            pass

    state.search_results = "\n\n".join(search_results)
    state.source_urls    = list(dict.fromkeys(state.source_urls))

    progress.progress(30)

    if not state.source_urls:
        progress.empty()
        status.empty()
        st.error("No sources found. Try a more specific topic.")
        return state

    # ── Stage 3: Scrape + Reader ──────────────────────────────────────────────

    st.session_state["current_stage"] = 3
    status.markdown("📄 **Reader Agent** — scraping and summarising content…")
    progress.progress(35)

    scraped_sources = []
    scrape_status   = st.empty()

    preferred  = [".gov",".edu","nih.gov","nature.com","arxiv.org","ieee.org","springer.com","ibm.com","microsoft.com","google.com"]
    pref_urls  = [u for u in state.source_urls if any(d in u.lower() for d in preferred)]
    other_urls = [u for u in state.source_urls if u not in pref_urls]
    state.source_urls = pref_urls + other_urls

    for url in state.source_urls[:5]:
        scrape_status.markdown(f"Scraping `{url[:80]}…`")
        try:
            content = scrape_url.func(url)
            if (
                len(content) > 500
                and not any(k in content.lower() for k in ["blocked","not acceptable","enable javascript","cloudflare","access denied","could not scrape"])
            ):
                scraped_sources.append(content)
                state.source_documents.append({
                    "source_id": len(state.source_documents) + 1,
                    "url": url,
                    "content": content[:3000],
                })
        except Exception:
            pass

    scrape_status.empty()

    if scraped_sources:
        time.sleep(10)
        reader_agent  = build_reader_agent()
        reader_result = reader_agent({
            "topic": topic,
            "plan":  "\n".join(state.plan),
            "sources": "\n\n".join(scraped_sources)[:5000],
        })
        state.scraped_content = reader_result
    else:
        state.scraped_content = "No source content available."

    progress.progress(50)

    if not state.source_documents:
        progress.empty()
        status.empty()
        st.error("No valid sources could be scraped.")
        return state

    # ── Stage 4: Verifier ─────────────────────────────────────────────────────

    st.session_state["current_stage"] = 4
    status.markdown("✅ **Verifier Agent** — cross-validating facts…")
    progress.progress(55)

    ver_input = "\n\n".join(
        f"SOURCE {d['source_id']}:\nURL: {d['url']}\nCONTENT: {d['content'][:3000]}"
        for d in state.source_documents
    )
    time.sleep(12)
    ver_result = _invoke_with_retry(verifier_chain, {
        "sources":  ver_input[:4000],
        "research": state.scraped_content[:2000],
    })
    state.verified_facts.append(ver_result)
    state.verified_research = ver_result

    progress.progress(65)

    # ── Stage 5: Writer ───────────────────────────────────────────────────────

    st.session_state["current_stage"] = 5
    status.markdown("✍️ **Writer Agent** — drafting report…")
    progress.progress(68)

    fmt_sources = "\n\n".join(
        f"SOURCE ID: {d['source_id']}\nURL:\n{d['url']}\nCONTENT:\n{d['content'][:1500]}"
        for d in state.source_documents
    )
    research_combined = (
        f"TOPIC:\n{state.topic}\n\n"
        f"RESEARCH PLAN:\n{chr(10).join(state.plan[:4])}\n\n"
        f"SOURCE DOCUMENTS:\n\n{fmt_sources[:1500]}\n\n"
        f"ORIGINAL RESEARCH:\n\n{state.scraped_content[:1200]}\n\n"
        f"VERIFIED RESEARCH:\n\n{state.verified_research[:800]}"
    )

    time.sleep(15)
    try:
        state.report = _invoke_with_retry(writer_chain, {"topic": state.topic, "research": research_combined})
    except RateLimitError:
        state.report = _invoke_with_retry(writer_chain_fast, {"topic": state.topic, "research": research_combined})

    progress.progress(80)

    # ── Stage 6: Critic ───────────────────────────────────────────────────────

    st.session_state["current_stage"] = 6
    status.markdown("🎯 **Critic Agent** — evaluating report quality…")

    time.sleep(12)
    state.feedback = _invoke_with_retry(critic_chain, {"report": state.report[:4000]})

    progress.progress(88)

    # ── Stage 7: Revision ─────────────────────────────────────────────────────

    st.session_state["current_stage"] = 7
    status.markdown("🔄 **Revision Agent** — improving the report…")

    time.sleep(12)
    state.revised_report = _invoke_with_retry(revision_chain, {
        "report":   state.report[:4000],
        "feedback": state.feedback[:1500],
    })

    progress.progress(100)
    status.markdown("✅ **Research complete!**")
    st.session_state["current_stage"] = 8

    return state


# ── Results display ───────────────────────────────────────────────────────────

def display_results(state):
    """Render final report first, then pipeline details in a collapsed section."""

    st.markdown("---")

    # ── Metrics row ───────────────────────────────────────────────────────────
    n_sources  = len(state.source_documents)
    n_plan     = len(state.plan)
    n_verified = len(state.verified_facts)
    word_count = len(state.revised_report.split())

    st.markdown(f"""
    <div class='metric-row'>
        <div class='metric-card'>
            <div class='metric-value'>{n_plan}</div>
            <div class='metric-label'>Research Areas</div>
        </div>
        <div class='metric-card'>
            <div class='metric-value'>{n_sources}</div>
            <div class='metric-label'>Sources Scraped</div>
        </div>
        <div class='metric-card'>
            <div class='metric-value'>{n_verified}</div>
            <div class='metric-label'>Verifications</div>
        </div>
        <div class='metric-card'>
            <div class='metric-value'>{word_count:,}</div>
            <div class='metric-label'>Word Count</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── FINAL REPORT (shown first) ────────────────────────────────────────────
    st.markdown("### 📑 Final Research Report")
    st.markdown(
        f"<div class='result-panel' style='white-space:pre-wrap; font-size:0.9rem; line-height:1.7;'>{state.revised_report}</div>",
        unsafe_allow_html=True,
    )

    # ── Download buttons ──────────────────────────────────────────────────────
    st.markdown("### 📥 Download Report")
    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="⬇️ Download Final Report (.md)",
            data=state.revised_report,
            file_name=f"research_report_{state.topic.replace(' ', '_')[:30]}.md",
            mime="text/markdown",
        )

    with col2:
        full_export = (
            f"# Research Report: {state.topic}\n\n"
            f"---\n\n## Research Plan\n\n"
            + "\n".join(state.plan)
            + f"\n\n---\n\n## Verified Facts\n\n{state.verified_research}"
            + f"\n\n---\n\n## Critic Feedback\n\n{state.feedback}"
            + f"\n\n---\n\n## Final Report\n\n{state.revised_report}"
            + "\n\n---\n\n## Sources\n\n"
            + "\n".join(f"- {d['url']}" for d in state.source_documents)
        )
        st.download_button(
            label="⬇️ Download Full Package (.md)",
            data=full_export,
            file_name=f"research_full_{state.topic.replace(' ', '_')[:30]}.md",
            mime="text/markdown",
        )

    # ── PIPELINE DETAILS (collapsed, shown after report) ──────────────────────
    st.markdown("---")
    with st.expander("🔬 View Pipeline Details", expanded=False):

        # Research Plan
        st.markdown("#### 🗺️ Research Plan")
        st.markdown(
            "<div class='result-panel'>"
            + "".join(f"<div style='margin:0.4rem 0; color:rgba(255,255,255,0.85);'>{item}</div>" for item in state.plan)
            + "</div>",
            unsafe_allow_html=True,
        )

        # Discovered Sources
        st.markdown("#### 🔗 Discovered Sources")
        st.markdown(
            "<div class='result-panel'>"
            + "".join(f"<div class='source-url'>🔗 {u}</div>" for u in state.source_urls[:10])
            + "</div>",
            unsafe_allow_html=True,
        )

        # Source Summaries
        if state.source_documents:
            st.markdown("#### 📄 Source Summaries")
            cols = st.columns(min(len(state.source_documents), 3))
            for i, doc in enumerate(state.source_documents):
                with cols[i % len(cols)]:
                    st.markdown(
                        f"<div class='result-panel'>"
                        f"<div class='panel-header'>Source {doc['source_id']}</div>"
                        f"<div style='font-size:0.78rem; color:#60a5fa; word-break:break-all; margin-bottom:0.5rem;'>{doc['url'][:60]}…</div>"
                        f"<div style='font-size:0.82rem; color:rgba(255,255,255,0.7);'>{doc['content'][:200]}…</div>"
                        f"</div>",
                        unsafe_allow_html=True,
                    )

        # Verified Facts
        st.markdown("#### ✅ Verified Facts")
        st.markdown(
            f"<div class='result-panel' style='white-space:pre-wrap;font-size:0.88rem;'>{state.verified_research}</div>",
            unsafe_allow_html=True,
        )

        # Critic Feedback
        st.markdown("#### 🎯 Critic Feedback")
        st.markdown(
            f"<div class='result-panel' style='white-space:pre-wrap;font-size:0.88rem;'>{state.feedback}</div>",
            unsafe_allow_html=True,
        )


# ── Main execution ────────────────────────────────────────────────────────────

if run_btn and topic.strip():
    try:
        state = run_pipeline_with_ui(topic.strip())
        st.session_state["last_state"] = state
        display_results(state)

    except Exception as e:
        st.error(f"**Pipeline error:** {str(e)}")
        st.info("If you see a rate limit error, wait 60 seconds and try again. Groq free-tier limits reset per minute.")

elif run_btn and not topic.strip():
    st.warning("Please enter a research topic first.")

elif "last_state" in st.session_state:
    # Show previous result without re-running
    st.info("Showing previous research result. Enter a new topic and click Research to run again.")
    display_results(st.session_state["last_state"])

else:
    # Welcome state
    st.markdown("""
    <div style='
        background: rgba(167,139,250,0.06);
        border: 1px solid rgba(167,139,250,0.15);
        border-radius: 16px;
        padding: 2.5rem;
        text-align: center;
        margin-top: 2rem;
    '>
        <div style='font-size:3rem; margin-bottom:1rem;'>🔬</div>
        <div style='font-size:1.3rem; font-weight:600; color:rgba(255,255,255,0.9); margin-bottom:0.75rem;'>
            Ready to Research
        </div>
        <div style='font-size:0.95rem; color:rgba(255,255,255,0.5); max-width:500px; margin:0 auto;'>
            Enter any topic above and click <strong style='color:#a78bfa;'>Research</strong>.
            The 7-agent pipeline will plan, search, verify, write, review and refine a
            full research report for you.
        </div>
        <div style='margin-top:1.5rem; display:flex; justify-content:center; gap:1rem; flex-wrap:wrap;'>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>🗺️ Planner</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>🔍 Search</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>📄 Reader</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>✅ Verifier</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>✍️ Writer</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>🎯 Critic</div>
            <div style='font-size:0.9rem; color:rgba(255,255,255,0.2); line-height:2;'>→</div>
            <div style='background:rgba(255,255,255,0.05); border-radius:8px; padding:0.5rem 1rem; font-size:0.82rem; color:rgba(255,255,255,0.5);'>🔄 Revision</div>
        </div>
    </div>
    """, unsafe_allow_html=True)