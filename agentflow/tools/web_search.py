from tavily import TavilyClient
from agentflow.config import TAVILY_API_KEY


def web_search(query: str) -> str:

    if not TAVILY_API_KEY:
        return "ERROR: TAVILY_API_KEY is missing."

    try:
        client = TavilyClient(api_key=TAVILY_API_KEY)

        response = client.search(
            query=query,
            max_results=5
        )

        results = []

        for item in response.get("results", []):
            results.append(
                f"Title: {item.get('title', '')}\n"
                f"URL: {item.get('url', '')}\n"
                f"Content: {item.get('content', '')[:500]}"
            )

        return "\n\n".join(results) or "No results found."

    except Exception as error:
        return f"ERROR: Web search failed: {error}"
