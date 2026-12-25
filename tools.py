import os
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

load_dotenv()


def get_tavily_client():
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise RuntimeError(
            "TAVILY_API_KEY is missing. Add it to your local .env file."
        )

    return TavilyClient(api_key=api_key)


@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information.
    Returns titles, URLs and snippets.
    """
    client = get_tavily_client()
    results = client.search(query=query, max_results=5)

    output = []

    for result in results.get("results", []):
        output.append(
            f"Title: {result.get('title', 'Untitled')}\n"
            f"URL: {result.get('url', '')}\n"
            f"Snippet: {result.get('content', '')[:500]}\n"
        )

    if not output:
        return "No relevant search results were found."

    return "\n----\n".join(output)


@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given HTTP or HTTPS URL."""
    try:
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            return "Invalid URL. Only HTTP and HTTPS URLs are supported."

        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript",
        ]):
            tag.decompose()

        content = soup.get_text(separator=" ", strip=True)

        if not content:
            return "No readable page content was found."

        return content[:5000]

    except requests.RequestException as error:
        return f"Could not retrieve URL: {error}"

    except Exception as error:
        return f"Could not scrape URL: {error}"