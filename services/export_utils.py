
import json
from datetime import datetime


def export_as_txt(messages):
    """Convert conversation messages into readable text."""

    lines = []

    lines.append("ContextAI Conversation")
    lines.append("=" * 40)
    lines.append("")

    for message in messages:
        role = message.get("role", "unknown").capitalize()
        content = message.get("content", "")

        lines.append(f"{role}:")
        lines.append(content)
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    return "\n".join(lines)


def export_as_json(messages):
    """Convert conversation messages into JSON."""

    export_data = {
        "application": "ContextAI",
        "exported_at": datetime.now().isoformat(),
        "total_messages": len(messages),
        "conversation": messages
    }

    return json.dumps(
        export_data,
        indent=4,
        ensure_ascii=False
    )
