from dotenv import load_dotenv
from langchain_groq import ChatGroq

import os

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError(
        "GROQ_API_KEY not found in environment. "
        "Please set it in your .env file or Streamlit secrets."
    )

# Primary model: llama-3.3-70b-versatile
# Used by the Writer agent for the highest-quality final report.
# Groq free-tier limit: ~6,000 tokens/min — used sparingly.
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# Fast model: llama-3.1-8b-instant
# Used by Planner, Reader, Verifier, Critic, and Revision agents.
# Groq free-tier limit: ~30,000 tokens/min — handles heavy context well.
llm_fast = ChatGroq(model="llama-3.1-8b-instant", temperature=0)