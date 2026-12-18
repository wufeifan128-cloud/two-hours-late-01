"""Two hours late excuse entry.

Under twenty-five words, sent to the boss: the alarm won
the disagreement and release had to be negotiated.
"""

import os

LINE = (
    "Sorry I'm late — my alarm and I had a disagreement, it "
    "won, and I have only just negotiated my release."
)


def main() -> None:
    assert len(LINE.split()) < 25, LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
