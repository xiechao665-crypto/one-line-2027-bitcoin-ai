"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.
"""

import os

PREDICTION = (
    "I expect 2027 to see at least one AI agent move $1M+ of Bitcoin "
    "on its own \u2014 and at least one lose real money doing the same."
)


def main() -> None:
    # Gate check (mirrors the competition gate, tightened to the 140-char
    # brief for this entry): UTF-8 text, 1-140 chars, exactly one line.
    assert 1 <= len(PREDICTION) <= 140, f"prediction is {len(PREDICTION)} chars"
    assert PREDICTION.strip() == PREDICTION, "prediction has stray whitespace"
    assert "\n" not in PREDICTION, "prediction must be a single line"
    assert "Bitcoin" in PREDICTION and "AI agent" in PREDICTION
    assert "2027" in PREDICTION, "prediction must be about 2027"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(PREDICTION)


if __name__ == "__main__":
    main()
