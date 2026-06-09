from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm_fast


revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a senior research editor.

Your job is to improve a research report using reviewer feedback.

Requirements:

- Fix weaknesses identified by the reviewer.
- Improve clarity.
- Improve organization.
- Improve readability.
- Improve flow.
- Remove unsupported claims.
- Strengthen arguments using ONLY information already present.

You MUST preserve the original report structure.

You MAY:

- Rewrite sentences
- Improve wording
- Improve transitions
- Remove weak or unsupported claims
- Clarify existing arguments

You MAY NOT:

- Add new sections
- Remove existing sections
- Rename section headings
- Change section order
- Add new findings
- Add new evidence
- Add new citations
- Add new statistics
- Add new sources
- Add new facts
- Add information not present in the original report

Critical Rules:

- Preserve every section heading exactly as written.
- Preserve section ordering exactly.
- If reviewer feedback requests information not present in the report, ignore that request.
- Only improve existing content.

Return only the revised report.
"""
    ),
    (
        "human",
        """
Original Report:

{report}

Critic Feedback:

{feedback}
"""
    )
])

revision_chain = revision_prompt | llm_fast | StrOutputParser()