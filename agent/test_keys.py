from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from tavily import TavilyClient

# Test Groq
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
r = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Say hello in one word"}]
)
print("Groq ✓:", r.choices[0].message.content)

# Test Tavily
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
results = tavily.search("Python programming", max_results=1)
print("Tavily ✓:", results["results"][0]["title"])