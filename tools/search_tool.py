from langchain.tools import tool
from ddgs import DDGS
from tenacity import retry, stop_after_attempt, wait_exponential


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=2,
        max=10
    )
)
def _execute_search(query: str) -> str:
    """Internal function that executes the search with retry logic."""
    print("\n" + "=" * 80)
    print("WEB SEARCH TOOL CALLED")
    print("QUERY:", query)
    print("=" * 80)

    try:
        results = DDGS().text(
            query,
            max_results=10
        )

    except Exception as e:
        return f"Search failed: {str(e)}"

    output = []

    blocked_domains = [
        "wikipedia.org",
        "medium.com",
        "quora.com",
        "reddit.com",
        "linkedin.com",
        "facebook.com",
        "instagram.com",
        "pinterest.com",
        "github.com"
    ]

    for result in results:

        url = result.get("href", "")

        # Skip low-quality sources
        if any(
            domain in url
            for domain in blocked_domains
        ):
            continue

        # Skip arXiv abstract pages
        if "arxiv.org/abs/" in url:
            continue

        output.append(
            f"Title: {result.get('title', '')}\n"
            f"URL: {url}\n"
            f"Snippet: {result.get('body', '')}\n"
        )

    result_text = "\n----\n".join(output)

    print("\nWEB SEARCH TOOL OUTPUT")
    print(result_text)
    print("=" * 80)

    return result_text


@tool
def web_search(query: str) -> str:
    """
    Search the web using DuckDuckGo.
    Returns titles, URLs and snippets.
    """
    return _execute_search(query)