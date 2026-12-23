"""Wheels: An Avoidable Risk

One-line entry (110 chars, cap 200) for Santa's funniest excuse
for the wrong gift.
"""

import os

ENTRY = "Ho ho! You ordered roller skates; I brought a snow shovel. My liability clerk called wheels an avoidable risk."


def main():
    assert "\n" not in ENTRY, "Entry must be a single line"
    assert len(ENTRY) <= 200, f"Entry is {len(ENTRY)} chars, cap is 200"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass

    print(ENTRY)
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
