"""
Lightweight extractor and validator for malformed JSON outputs from LLMs.
Full interactive browser version: https://www.aiandia.com/en/applications/validateur-json-ia/
"""

import json
import re
from typing import Any, Tuple


def clean_llm_json(raw_text: str) -> str:
    """Extract JSON block from markdown fences/prose and strip trailing commas."""
    if not raw_text:
        return ""

    text = raw_text.strip()

    # Extract content inside ```json ... ``` or ``` ... ``` fences if present
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text, re.IGNORECASE)
    if fence_match:
        text = fence_match.group(1).strip()
    else:
        # Fallback: slice from first { or [ to last } or ]
        start_obj = text.find("{")
        start_arr = text.find("[")
        starts = [i for i in (start_obj, start_arr) if i != -1]
        if starts:
            start = min(starts)
            end = max(text.rfind("}"), text.rfind("]"))
            if end > start:
                text = text[start : end + 1]

    # Remove trailing commas before } or ]
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return text.strip()


def extract_and_validate_json(raw_text: str, indent: int = 2) -> Tuple[Any, str]:
    """Return parsed Python object and pretty-printed JSON string, or raise ValueError."""
    cleaned = clean_llm_json(raw_text)
    if not cleaned:
        raise ValueError("No JSON structure found in input text.")

    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON syntax at line {exc.lineno}, column {exc.colno}: {exc.msg}") from exc

    return parsed, json.dumps(parsed, indent=indent, ensure_ascii=False)


if __name__ == "__main__":
    sample = 'Here is the output:\n```json\n{"model": "qwen2.5", "valid": true,}\n```'
    _, pretty = extract_and_validate_json(sample)
    print(pretty)
