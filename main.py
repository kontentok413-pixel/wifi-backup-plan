"""Wi-Fi backup plan bounty entry.

Comic mechanism: neighbor social-engineering heist. Instead of spelling out
"I steal my neighbor's Wi-Fi password," the line builds through suburban
bribery (baking banana bread), an emotional toll (knee-surgery monologue), and
an understated extraction payoff (the dog's full name and adoption year) so
the reader connects the password punchline themselves.
"""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I bake my neighbor banana bread, "
    "survive his knee-surgery monologue, and leave with his dog's "
    "full name and adoption year."
)


def validate_entry(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no line breaks.")
    if not (1 <= len(text) <= 240):
        raise ValueError(f"Entry must be 1-240 characters, got {len(text)}.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
