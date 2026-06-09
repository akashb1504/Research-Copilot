from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class ResearchState:

    session_id: str = field(default_factory=lambda: str(uuid4()))

    topic: str = ""

    plan: list = field(default_factory=list)

    sources: list = field(default_factory=list)

    search_results: str = ""

    scraped_content: str = ""

    source_documents: list = field(default_factory=list)

    verified_facts: list = field(default_factory=list)

    verified_research: str = ""

    report: str = ""

    feedback: str = ""

    revised_report: str = ""

    metadata: dict = field(default_factory=dict)
   
    source_urls: list = field(default_factory=list)

    s3_report_key: str = ""

    s3_revised_report_key: str = ""

    
