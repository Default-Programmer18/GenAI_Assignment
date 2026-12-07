from datetime import datetime, timezone
import json
from pathlib import Path


def append_llm_log(
    model,
    mode,
    text,
    answer,
    temperature,
    max_tokens,
    log_path="logs/llm_logs.txt",
):
    """Store each LLM call in a readable, multi-line format directly in the log file."""
    path = Path(log_path)
    
    path.parent.mkdir(parents=True, exist_ok=True)

    # Parse JSON response if valid so it saves with indentation and real newlines
    cleaned = (answer or "").strip()
    if cleaned.startswith("```"):
        cleaned = (
            cleaned.removeprefix("```json")
            .removeprefix("```")
            .removesuffix("```")
            .strip()
        )

    try:
        parsed_answer = json.loads(cleaned)
        pretty_answer = json.dumps(parsed_answer, indent=2, ensure_ascii=False)
    except (json.JSONDecodeError, TypeError):
        pretty_answer = answer or ""

    timestamp = datetime.now(timezone.utc).isoformat()

    entry = (
        "====================================================================\n"
        f"TIMESTAMP        : {timestamp}\n"
        f"MODEL            : {model}\n"
        f"INSTRUCTION_MODE : {mode}\n"
        f"TEMPERATURE      : {temperature}\n"
        f"MAX_TOKENS       : {max_tokens}\n"
        "--------------------------------------------------------------------\n"
        "INPUT_TEXT:\n"
        f"{text.strip()}\n"
        "--------------------------------------------------------------------\n"
        "RESPONSE:\n"
        f"{pretty_answer}\n"
        "====================================================================\n\n"
    )

    with path.open("a", encoding="utf-8") as f:
        f.write(entry)