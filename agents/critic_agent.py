from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from config import llm_fast


critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a senior research reviewer.

Evaluate reports using professional research standards.

Review the report based on:

1. Accuracy
2. Evidence Quality
3. Source Credibility
4. Depth of Analysis
5. Completeness
6. Clarity
7. Research Rigor
8. Objectivity

Scoring Guidelines:

9-10:
Excellent research with strong evidence and deep analysis.

7-8:
Good research with minor weaknesses.

5-6:
Average research with noticeable gaps.

3-4:
Weak research with major issues.

1-2:
Poor research with serious deficiencies.

Be highly critical.

Penalize:

- Unsupported claims
- Weak sources
- Missing evidence
- Shallow analysis
- Missing limitations
- Lack of source diversity
- Repetition
- Generic conclusions

Provide actionable feedback.
"""
    ),
    (
        "human",
        """
Review the report below.

Report:
{report}

Respond EXACTLY in this format:

Score: X/10

Strengths:
- ...
- ...
- ...

Areas to Improve:
- ...
- ...
- ...

One line verdict:
...
"""
    ),
])

critic_chain = critic_prompt | llm_fast | StrOutputParser()