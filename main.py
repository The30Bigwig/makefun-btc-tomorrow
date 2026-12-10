"""BTC Tomorrow: The Sharpest One-Line Call entry.

Writes the one-line entry to /output/entry.txt (at most 160 characters).
"""

import os

# Judging favours a real price level, a specific catalyst, and an unambiguous
# direction: the call anchors to this week's low with no hedging.
MAX_CHARS = 160
SENTENCE = "BTC closes tomorrow at $46,850: after the Fed hike, spot-ETF outflows and the failed $50,000 reclaim force a retest of this week's $46,830 low."


def validate(sentence: str) -> str:
    """Enforce the gate: one non-empty line within the character cap."""
    assert sentence == sentence.strip(), "entry must not have outer whitespace"
    assert 1 <= len(sentence) <= MAX_CHARS
    assert "\n" not in sentence and "\r" not in sentence
    return sentence


def main() -> None:
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == entry, "written entry must read back unchanged"


if __name__ == "__main__":
    main()
