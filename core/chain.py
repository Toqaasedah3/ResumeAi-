import json
import re
from typing import Any, Dict
from .prompts import (
    EXTRACT_STRUCTURED,
    PROFILE_PROMPT,
    CAREER_PATHS_PROMPT,
    LEARNING_PLAN_PROMPT,
)
from .llm_client import llm_chat

_JSON_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE)

def _repair_json(s: str) -> str:
    """
    تنظيف خفيف لردود الـ LLM:
    - إزالة code fences
    - قصّ النص على أول { وآخر }
    - إزالة الفواصل المتروكة قبل } أو ] (trailing commas)
    """
    if not isinstance(s, str):
        return ""
    s = _JSON_FENCE_RE.sub("", s.strip())
    start = s.find("{")
    end = s.rfind("}")
    if start != -1 and end != -1 and end > start:
        s = s[start : end + 1]
    s = re.sub(r",\s*([}\]])", r"\1", s)
    return s.strip()

def _call_json(prompt: str) -> Dict[str, Any]:
    out = llm_chat(prompt)
    fixed = _repair_json(out)
    try:
        return json.loads(fixed)
    except Exception as e:
        raise RuntimeError(f"JSON parse failed: {e}\nRaw: {out[:1200]}")

def extract_structured(resume_text: str) -> dict:
    return _call_json(EXTRACT_STRUCTURED.format(resume_text=resume_text))

def build_profile(structured: dict) -> dict:
    return _call_json(PROFILE_PROMPT.format(structured_json=json.dumps(structured, ensure_ascii=False)))

def suggest_paths(structured: dict, profile: dict) -> dict:
    return _call_json(
        CAREER_PATHS_PROMPT.format(
            structured_json=json.dumps(structured, ensure_ascii=False),
            profile_json=json.dumps(profile, ensure_ascii=False),
        )
    )

def learning_plan(structured: dict, profile: dict, paths: dict) -> dict:
    return _call_json(
        LEARNING_PLAN_PROMPT.format(
            structured_json=json.dumps(structured, ensure_ascii=False),
            profile_json=json.dumps(profile, ensure_ascii=False),
            paths_json=json.dumps(paths, ensure_ascii=False),
        )
    )
