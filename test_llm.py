# test_llm.py
import os, requests, json

API_KEY = os.getenv("OPENROUTER_API_KEY") or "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"
MODEL = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.1-70b-instruct")
URL   = "https://openrouter.ai/api/v1/chat/completions"

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user",   "content": "Reply with JSON only: {\"ping\":\"pong\"} and nothing else."}
]

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "https://resumeai.local",
    "X-Title": "LLM Quick Test"
}

payload = {
    "model": MODEL,
    "messages": messages,
    "temperature": 0.0,
    "max_tokens": 50
}

try:
    r = requests.post(URL, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    content = r.json()["choices"][0]["message"]["content"]
    print("Raw model content:\n", content)
    # حاول نحول لـ JSON للتحقق
    try:
        print("\nParsed JSON:", json.loads(content))
    except Exception as e:
        print("\nNote: content is not strict JSON (parsing failed):", e)
except Exception as e:
    print("Request failed:", e)
