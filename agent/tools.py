import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

def tavily_search(query: str) -> str:
    if not query or not query.strip():
        return "No query provided."
    
    url = "https://api.tavily.com/search"
    headers = {"Authorization": f"Bearer {TAVILY_API_KEY}", "Content-Type": "application/json"}
    payload = {"query": query, "max_results": 5, "search_depth": "basic"}

    try:
        res = requests.post(url, headers=headers, json=payload, timeout=10)
        res.raise_for_status()
        results = res.json().get("results", [])
        return "\n".join([f"- {r.get('content', '')}" for r in results]) if results else "No results found."
    except Exception as e:
        return f"Search error: {str(e)}"

def stream_llm(prompt: str):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": "openai/gpt-4o-mini",
        "stream": True,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.5
    }

    with requests.post(url, headers=headers, json=payload, stream=True) as r:
        for line in r.iter_lines():
            if line.startswith(b"data: "):
                data = line.decode().replace("data: ", "").strip()
                if data == "[DONE]": break
                try:
                    content = json.loads(data)["choices"][0].get("delta", {}).get("content", "")
                    if content: yield content
                except: continue