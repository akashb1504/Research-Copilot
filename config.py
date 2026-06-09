from dotenv import load_dotenv
from langchain_groq import ChatGroq

import os

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError(
        "GROQ_API_KEY not found in environment."
    )

# Primary model: llama-3.3-70b-versatile
# Used ONLY by the Writer agent for the highest-quality final report.
# Free-tier limits: ~6,000 tokens/min — use sparingly.
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# Fast model: llama-3.1-8b-instant
# Used by Reader, Verifier, Critic, and Revision agents.
# Free-tier limits: ~30,000 tokens/min — handles heavy context well.
llm_fast = ChatGroq(model="llama-3.1-8b-instant", temperature=0)


AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

S3_BUCKET_NAME = os.getenv(
    "S3_BUCKET_NAME",
    "research-copilot-storage-2026"
)

DYNAMODB_TABLE_NAME = os.getenv(
    "DYNAMODB_TABLE_NAME",
    "ResearchSessions"
)