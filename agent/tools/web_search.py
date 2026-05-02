from dotenv import load_dotenv
load_dotenv()

from tavily import TavilyClient
import os

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def web_search(query: str) -> str:
    results = client.search(query, max_results=5, search_depth="advanced")
    output = []
    for r in results["results"]:
        output.append(f"[{r['title']}]({r['url']})\n{r['content'][:300]}")
    return "\n\n".join(output)