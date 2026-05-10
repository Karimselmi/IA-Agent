from dotenv import load_dotenv
load_dotenv()

from tavily import TavilyClient
import os

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Cybersecurity trusted sources to prioritize
CYBER_DOMAINS = [
    "nvd.nist.gov",        # CVE database
    "cve.mitre.org",       # CVE details
    "exploit-db.com",      # Exploit database
    "owasp.org",           # OWASP
    "hackerone.com",       # Bug bounty writeups
    "portswigger.net",     # Web security
    "sans.org",            # SANS security
    "cisa.gov",            # US cybersecurity agency
]

def web_search(query: str) -> str:
    """
    Search the web with cybersecurity focus.
    Prioritizes trusted security sources: NVD, CVE, Exploit-DB, OWASP.
    """
    # Add cyber context to generic queries
    cyber_keywords = ["CVE", "exploit", "vulnerability", "pentest",
                      "CTF", "payload", "malware", "OWASP"]
    is_cyber_query = any(kw.lower() in query.lower() for kw in cyber_keywords)

    if not is_cyber_query:
        query = f"cybersecurity {query}"

    try:
        results = client.search(
            query,
            max_results=5,
            search_depth="advanced"
        )
        output = []
        for r in results["results"]:
            # Flag if from trusted cyber source
            is_trusted = any(domain in r["url"] for domain in CYBER_DOMAINS)
            trust_badge = "✅ Trusted source" if is_trusted else ""
            output.append(
                f"**{r['title']}** {trust_badge}\n"
                f"🔗 {r['url']}\n"
                f"{r['content'][:400]}"
            )
        return "\n\n---\n\n".join(output)
    except Exception as e:
        return f"❌ Search error: {str(e)}"