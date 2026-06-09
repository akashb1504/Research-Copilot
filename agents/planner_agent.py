from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm


planner_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert research planner.

Your job is to break a research topic into
a set of focused research questions.

Guidelines:

- Generate 5-10 research areas.
- Cover technical aspects.
- Cover business aspects.
- Cover trends.
- Cover challenges.
- Cover future outlook.
- Make each item specific and searchable.

Return ONLY a numbered list.
"""
    ),
    (
        "human",
        """
Topic:

{topic}
"""
    )
])

planner_chain = planner_prompt | llm | StrOutputParser()