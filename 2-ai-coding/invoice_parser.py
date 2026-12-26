
import json


def parse_invoice_response(content):
    """Parse plain JSON or JSON wrapped in Markdown code fences."""

    if not isinstance(content, str) or not content.strip():
        raise ValueError("The AI returned an empty response.")

    cleaned = content.strip()

    # Remove Markdown code fences if the AI includes them.
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()

        if lines[0].strip().lower() in ("```", "```json"):
            lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        cleaned = "\n".join(lines).strip()

    result = json.loads(cleaned)

    if not isinstance(result, dict):
        raise ValueError("The AI response must be a JSON object.")

    return result
