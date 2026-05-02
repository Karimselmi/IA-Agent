from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
import os
import re
from .prompts import SYSTEM_PROMPT
from .tools.web_search import web_search
from .tools.pdf_rag import analyze_pdf
from .tools.code_exec import run_code
from .tools.memory import save_to_memory, retrieve_from_memory

# Primary and fallback API keys
GROQ_KEYS = [
    os.getenv("GROQ_API_KEY"),
    os.getenv("GROQ_API_KEY_2"),
]

def get_client(key):
    return OpenAI(
        api_key=key,
        base_url="https://api.groq.com/openai/v1"
    )

TOOLS = {
    "web_search": web_search,
    "analyze_pdf": analyze_pdf,
    "run_code": run_code,
    "save_to_memory": save_to_memory,
    "retrieve_from_memory": retrieve_from_memory,
}

def parse_action(text: str):
    match = re.search(r'Action:\s*(\w+)\((.+?)\)', text, re.DOTALL)
    if match:
        return match.group(1).strip(), match.group(2).strip().strip('"\'')
    return None, None

def call_groq(messages, stop=None):
    """Try each API key in order, switch on 429."""
    for key in GROQ_KEYS:
        if not key:
            continue
        try:
            client = get_client(key)
            kwargs = dict(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0.1,
                max_tokens=2048,
            )
            if stop:
                kwargs["stop"] = stop
            response = client.chat.completions.create(**kwargs)
            return response
        except Exception as e:
            if "429" in str(e):
                print(f"⚠️ Key rate limited, trying next key...")
                continue
            raise e
    raise Exception("❌ All API keys have hit their rate limit. Please wait and try again.")

def run_agent(user_message: str, history: list) -> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for h in history:
        try:
            if isinstance(h, dict):
                messages.append({"role": h["role"], "content": h["content"]})
            elif isinstance(h, (list, tuple)) and len(h) == 2:
                if h[0]: messages.append({"role": "user", "content": str(h[0])})
                if h[1]: messages.append({"role": "assistant", "content": str(h[1])})
        except Exception:
            continue

    messages.append({"role": "user", "content": user_message})

    print(f"\n{'='*50}")
    print(f"USER: {user_message}")
    print(f"{'='*50}")

    for step in range(8):
        try:
            response = call_groq(messages, stop=["Observation:"])
        except Exception as e:
            return str(e)

        reply = response.choices[0].message.content
        if not reply or not reply.strip():
            break

        print(f"\n[Step {step+1}]:\n{reply}")

        if "Final Answer:" in reply:
            return reply.split("Final Answer:")[-1].strip()

        tool_name, tool_arg = parse_action(reply)

        if tool_name and tool_name in TOOLS:
            print(f"\n→ Calling: {tool_name}({tool_arg})")
            try:
                observation = TOOLS[tool_name](tool_arg)
            except Exception as e:
                observation = f"Tool error: {str(e)}"
            print(f"→ Result: {str(observation)[:200]}")

            full_turn = reply + f"\nObservation: {observation}"
            messages.append({"role": "assistant", "content": full_turn})
            messages.append({
                "role": "user",
                "content": "Continue reasoning. End with 'Final Answer:'"
            })
        else:
            messages.append({"role": "assistant", "content": reply})
            messages.append({
                "role": "user",
                "content": "Please provide your Final Answer now."
            })

    try:
        response = call_groq(messages)
        reply = response.choices[0].message.content
        if "Final Answer:" in reply:
            return reply.split("Final Answer:")[-1].strip()
        return reply
    except Exception as e:
        return str(e)