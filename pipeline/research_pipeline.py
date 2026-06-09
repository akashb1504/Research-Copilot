from groq.types.audio import transcription_create_params
from groq.types.audio import transcription_create_params
from groq.types.audio import transcription_create_params
from agents.planner_agent import planner_chain
from agents.reader_agent import build_reader_agent
from agents.verifier_agent import verifier_chain
from agents.writer_agent import writer_chain, writer_chain_fast
from agents.critic_agent import critic_chain
from agents.revision_agent import revision_chain
from agents.search_agent import build_search_agent
from tools.scraper_tool import scrape_url

from models.state import ResearchState

import re
import time
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)
from groq import RateLimitError
from services.s3_service import upload_text
from services.dynamodb_service import save_session


def _is_rate_limit(exc: Exception) -> bool:
    """Detect Groq rate limit errors (HTTP 429)."""
    return isinstance(exc, RateLimitError) or (
        hasattr(exc, "status_code") and exc.status_code == 429
    )


@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=2, min=15, max=90),
    retry=retry_if_exception_type(RateLimitError),
    reraise=True,
)
def _invoke_with_retry(chain, inputs: dict) -> str:
    """Invoke a LangChain chain with automatic retry on rate limit errors."""
    return chain.invoke(inputs)


def run_research_pipeline(topic: str) -> ResearchState:

    state = ResearchState(topic=topic)

    # ============================================================
    # STEP 1 - PLANNER
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 1 - PLANNER")
    print("=" * 60)

    plan = _invoke_with_retry(planner_chain, {"topic": topic})

    state.plan = [
        item.strip()
        for item in plan.split("\n")
        if item.strip()
    ]

    print("Planner completed.")

    print("\nRESEARCH PLAN")
    print("-" * 60)

    for item in state.plan[:3]:
        print(item)
        
    # ============================================================
    # STEP 2 - SEARCH AGENT
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 2 - SEARCH AGENT")
    print("=" * 60)

    search_agent = build_search_agent()

    search_results = []

    for item in state.plan[:3]:

        clean_question = re.sub(
            r"^\d+\.\s*",
            "",
            item
        )

        query = (
            f"{topic} "
            f"{clean_question} "
        )

        print("\nSearching:")
        print(query)

        try:

            result = search_agent({
                "topic": topic,
                "question": clean_question
            })
            
            result_text = result

            print("\nSEARCH TOOL OUTPUT")
            print("-" * 60)
            print(result_text[:2000])
            print("-" * 60)

            search_results.append(result_text)

            urls = re.findall(
                r"https?://[^\s`)>\"']+", result_text)

            print(f"Found {len(urls)} URLs")

            state.source_urls.extend(urls)

        except Exception as e:

            print(
                f"Search failed: {str(e)}"
            )

    state.search_results = "\n\n".join(
        search_results
    )

    state.sources.append({
        "type": "search_results",
        "content": state.search_results
    })

    print("\nSearch completed.")

    print("\nDISCOVERED URLS")
    print("-" * 60)

    state.source_urls = list(
        dict.fromkeys(state.source_urls)
    )

    preferred_domains = [
        ".gov",
        ".edu",
        "nih.gov",
        "ncbi.nlm.nih.gov",
        "nature.com",
        "science.org",
        "arxiv.org",
        "ieee.org",
        "acm.org",
        "springer.com",
        "sciencedirect.com",
        "researchgate.net",
        "ibm.com",
        "microsoft.com",
        "google.com"
    ]

    preferred_urls = []
    other_urls = []

    for url in state.source_urls:

        if any(
            domain in url.lower()
            for domain in preferred_domains
        ):
            preferred_urls.append(url)

        else:
            other_urls.append(url)

    state.source_urls = (
        preferred_urls +
        other_urls
    )

    for url in state.source_urls:
        print(url)

    # Validation: Check if sources were found
    if not state.source_urls:
        print("\n⚠️ WARNING: No sources found for this topic.")
        state.report = "Research failed: No sources could be discovered."
        state.revised_report = state.report
        return state

    # ============================================================
    # STEP 3 - SCRAPING SOURCES
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 3 - SCRAPING SOURCES")
    print("=" * 60)

    scraped_sources = []

    for url in state.source_urls[:5]:

        try:

            print(f"Scraping: {url}")

            content = scrape_url.func(url)

            if (
                len(content) > 500
                and "blocked" not in content.lower()
                and "not acceptable" not in content.lower()
                and "enable javascript" not in content.lower()
                and "cloudflare" not in content.lower()
                and "access denied" not in content.lower()
                and "could not scrape" not in content.lower()
            ):

                scraped_sources.append(content)

                state.source_documents.append({
                    "source_id": len(state.source_documents) + 1,
                    "url": url,
                    "content": content[:3000]
                })

        except Exception as e:

            print(f"Failed scraping {url}: {e}")


    # ============================================================
    # STEP 3B - READER AGENT
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 3B - READER")
    print("=" * 60)

    if not scraped_sources:

        print("No sources successfully scraped.")

        state.scraped_content = (
            "No source content available."
        )

    else:

        print("\nWaiting 10 s before calling Reader (rate limit buffer)...")
        time.sleep(10)

        reader_agent = build_reader_agent()

        reader_input = "\n\n".join(scraped_sources)

        reader_result = reader_agent({
            "topic": topic,
            "plan": "\n".join(state.plan),
            "sources": reader_input[:5000]
        })

        state.scraped_content = reader_result

    print("Reader completed.")

    print("\nSOURCE DOCUMENTS")
    print("-" * 60)

    for doc in state.source_documents:

        print(
            f"Source {doc['source_id']}"
        )

        print(
            f"URL: {doc['url']}"
        )

        print(
            f"Length: {len(doc['content'])}"
        )

        print("-" * 60)

    verification_input = []

    for source in state.source_documents:
        verification_input.append(
            f"""SOURCE {source['source_id']}:
URL: {source['url']}
CONTENT: {source['content'][:3000]}"""
        )

    verification_sources_text = "\n\n".join(verification_input)
        

    if not state.source_documents:

        print("No valid source documents found.")

        state.report = (
            "Research failed because no valid sources "
            "could be scraped."
        )

        state.revised_report = state.report

        return state

    # ============================================================
    # STEP 4 - VERIFIER
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 4 - VERIFIER")
    print("=" * 60)

    print("\nWaiting 12 s before calling Verifier (rate limit buffer)...")
    time.sleep(12)

    verification_result = _invoke_with_retry(verifier_chain, {
        "sources": verification_sources_text[:4000],
        "research": state.scraped_content[:2000]
    })

    state.verified_facts.append(
        verification_result
    )

    state.verified_research = (
        verification_result
    )

    print("Verification completed.")

    # ============================================================
    # STEP 5 - WRITER
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 5 - WRITER")
    print("=" * 60)

    formatted_sources = []

    for source in state.source_documents:

        formatted_sources.append(
            f"""
SOURCE ID: {source['source_id']}

URL:
{source['url']}

CONTENT:
{source['content'][:1500]}
"""
        )

    source_context = "\n\n".join(
        formatted_sources
    )

    research_combined = f"""
TOPIC:
{state.topic}

RESEARCH PLAN:
{chr(10).join(state.plan[:4])}

SOURCE DOCUMENTS:

{source_context[:1500]}

ORIGINAL RESEARCH:

{state.scraped_content[:1200]}

VERIFIED RESEARCH:

{state.verified_research[:800]}

Instructions:
- Use verified findings first.
- Cite source URLs whenever possible.
- Prefer evidence appearing in source documents.
- Avoid unsupported claims.
- Synthesize information across sources.
"""

    print("\nWaiting 15 s before calling Writer (70b model — rate limit buffer)...")
    time.sleep(15)

    try:
        state.report = _invoke_with_retry(writer_chain, {
            "topic": state.topic,
            "research": research_combined
        })
        print("Report generated with llama-3.3-70b-versatile.")
    except RateLimitError:
        print(
            "\n[WARNING] llama-3.3-70b-versatile daily quota exhausted. "
            "Falling back to llama-3.1-8b-instant for Writer.\n"
        )
        state.report = _invoke_with_retry(writer_chain_fast, {
            "topic": state.topic,
            "research": research_combined
        })
        print("Report generated with llama-3.1-8b-instant (fallback).")

    # ============================================================
    # STEP 6 - CRITIC
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 6 - CRITIC")
    print("=" * 60)

    print("\nWaiting 12 s before calling Critic (rate limit buffer)...")
    time.sleep(12)

    state.feedback = _invoke_with_retry(critic_chain, {
        "report": state.report[:4000]
    })

    print("Review completed.")

    # ============================================================
    # STEP 7 - REVISION
    # ============================================================

    print("\n" + "=" * 60)
    print("STEP 7 - REVISION")
    print("=" * 60)

    print("\nWaiting 12 s before calling Revision agent (rate limit buffer)...")
    time.sleep(12)

    state.revised_report = _invoke_with_retry(revision_chain, {
        "report": state.report[:4000],
        "feedback": state.feedback[:1500]
    })

    print("Revision completed.")

    print("\nUploading artifacts to S3...")

    report_key = (
        f"reports/"
        f"{state.session_id}/"
        f"report.md"
    )

    revised_key = (
        f"revised/"
        f"{state.session_id}/"
        f"revised_report.md"
    )

    sources_key = (
        f"sources/"
        f"{state.session_id}/"
        f"sources.json"
    )
    import json

    upload_text(
        state.report,
        report_key
    )

    upload_text(
        state.revised_report,
        revised_key
    )

    upload_text(
        json.dumps(
            state.source_documents,
            indent=2
        ),
        sources_key
    )

    print("S3 upload completed.")

    print("Saving metadata to DynamoDB...")

    save_session(
        session_id=state.session_id,
        topic=state.topic,
        plan=state.plan,
        source_urls=state.source_urls,
        report_key=report_key,
        revised_report_key=revised_key
    )

    print("DynamoDB save completed.")

    return state


if __name__ == "__main__":

    topic = input(
        "\nEnter a research topic: "
    ).strip()

    result = run_research_pipeline(topic)

    print("\n" + "=" * 80)
    print("FINAL REPORT")
    print("=" * 80)
    print(result.report)

    print("\n" + "=" * 80)
    print("CRITIC FEEDBACK")
    print("=" * 80)
    print(result.feedback)

    print("\n" + "=" * 80)
    print("REVISED REPORT")
    print("=" * 80)
    print(result.revised_report)