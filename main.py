"""BTC Tomorrow: The Sharpest One-Line Call entry.

Writes the one-line entry to /output/entry.txt (at most 160 characters).
"""

import os

SENTENCE = "BTC closes tomorrow at $46,850: after the Fed hike, spot-ETF outflows and the failed $50,000 reclaim force a retest of this week's $46,830 low."


def main() -> None:
    assert 1 <= len(SENTENCE) <= 160
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
