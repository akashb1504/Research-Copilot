from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm_fast


def build_reader_agent():
    """
    Build a reader agent that extracts findings from source content.
    Returns a callable that accepts scraped source content.
    """
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are a professional research analyst.

Your job is to analyze already-scraped source content and extract key findings.

Instructions:
1. Read all source content carefully.
2. Extract major findings and key facts.
3. Extract statistics and evidence.
4. Extract technical details and expert opinions.
5. Identify consensus across sources.
6. Organize findings according to the research plan.
7. Only use supplied source content - do not invent information.
8. Preserve quantitative evidence and source attribution.
9. Return detailed, factual research notes."""
        ),
        (
            "human",
            """Research Topic: {topic}

Research Plan:
{plan}

Scraped Sources:
{sources}

Analyze these sources and extract all relevant findings, statistics, and insights."""
        )
    ])
    
    chain = prompt | llm_fast | StrOutputParser()
    
    def reader_handler(input_dict):
        """Execute reader analysis and return findings."""
        return chain.invoke(input_dict)
    
    return reader_handler