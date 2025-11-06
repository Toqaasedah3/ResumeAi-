# core/health.py
from .llm_client import call_openrouter

def llm_healthcheck(model: str | None = None) -> tuple[bool, str]:
    messages = [
        {"role": "system", "content": "Reply with exactly: pong"},
        {"role": "user", "content": "ping"},
    ]
    try:
        out = call_openrouter(messages, temperature=0.0)
        ok = out.strip() in ("pong", '{"pong":true}', '{"pong": true}')
        return ok, out
    except Exception as e:
        return False, f"ERR: {e}"
