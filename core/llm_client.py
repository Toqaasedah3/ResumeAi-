# core/llm_client.py
import os
import requests
from typing import Optional, Dict, Any, List

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def _get_api_key() -> str:
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("Missing OPENROUTER_API_KEY (set in .env or st.secrets)")
    return key

def _get_model() -> str:
    return os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.1-70b-instruct")

def call_openrouter(
    messages: List[Dict[str, Any]],
    temperature: float = 0.2,
    max_tokens: int = 1400,
    response_format: Optional[Dict[str, Any]] = None,
) -> str:
    api_key = _get_api_key()
    model = _get_model()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://resumeai.local",
        "X-Title": "Resume Career Paths (Streamlit)",
    }
    payload: Dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if response_format or os.getenv("OPENROUTER_FORCE_JSON") == "1":
        payload["response_format"] = response_format or {"type": "json_object"}

    r = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=90)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

def llm_chat(user_content: str) -> str:
    messages = [
        {"role": "system", "content": "You are a precise JSON generator. Return ONLY JSON."},
        {"role": "user",   "content": user_content},
    ]
    return call_openrouter(messages)
