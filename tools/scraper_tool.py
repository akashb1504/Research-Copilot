from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tenacity import retry
from tenacity import stop_after_attempt
from tenacity import wait_exponential


@tool
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=2,
        max=10
    )
)
def scrape_url(url: str) -> str:
    """
    Scrape and return clean text content from a given URL.
    """

    try:
        resp = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent":
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            }
        )

        resp.raise_for_status()

        soup = BeautifulSoup(
            resp.text,
            "html.parser"
        )

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        
        return f"""
        URL: {url}

        CONTENT:

        {text[:3000]}
        """

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"