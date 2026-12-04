# llm-json-repair-lite

Lightweight, zero-dependency Python utility to extract JSON blocks from raw LLM responses (Markdown code fences, trailing commas, conversational wrappers) and validate syntax.

> **Need strict repair prompt generation & instant visual formatting?**  
> Try the full interactive browser utility with automatic repair prompt drafting and one-click formatting on **[AIANDIA JSON Validator & Repair Tool](https://www.aiandia.com/en/applications/validateur-json-ia/)**.

## Features

- Strips surrounding Markdown code fences (` ```json ` / ` ``` `) and conversational preamble/postscript text.
- Removes common LLM syntax errors such as trailing commas before closing brackets or braces.
- Validates and pretty-prints recovered JSON payloads using Python's built-in `json` module.
- Zero external dependencies.

## Quick Start

    from json_repair import extract_and_validate_json

    raw_llm_output = """
    Sure! Here is the structured JSON response you requested:
    ```json
    {
      "status": "ok",
      "items": ["alpha", "beta",],
    }
    ```
    Hope this helps!
    """

    parsed, formatted = extract_and_validate_json(raw_llm_output)
    print(formatted)

## Full Web Utility & More AI Tools

- **Interactive JSON Validator & Repair Prompt Generator:** https://www.aiandia.com/en/applications/validateur-json-ia/
- **AIANDIA Web Utilities & Research:** https://www.aiandia.com/en/

## License

MIT License — This standalone CLI/library snippet is open-source. The full web application and user interface remain proprietary to AIANDIA.
