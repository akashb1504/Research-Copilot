from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm
from tools.search_tool import web_search


def build_search_agent():
    """
    Build a search agent that performs web searches.
    Returns a callable that accepts a dict with 'topic' and 'question' keys.
    """
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are a research retrieval specialist.

Your job is to search the web for information about the given topic and question.

Instructions:
1. Use the provided search query to find relevant sources.
2. Return only the search results.
3. Do not summarize or analyze.
4. Provide titles, URLs, and snippets from the results."""
        ),
        (
            "human",
            """Topic: {topic}

Question: {question}

Search for relevant sources and return the results."""
        )
    ])
    
    chain = prompt | llm | StrOutputParser()
    
    def search_handler(input_dict):
        """Execute search and return results."""
        topic = input_dict.get("topic", "")
        question = input_dict.get("question", "")
        query = f"{topic} {question}"
        
        # Call the search tool's underlying function
        search_results = web_search.func(query)
        return search_results
    
    return search_handler