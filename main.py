"""I've Met Your Dad

One-line entry for Santa's funniest excuse for the wrong gift.
A flustered Santa swaps the toy rocket for a fire extinguisher
and the excuse confesses itself in the last five words.
"""

import os

ENTRY = (
    "Ho ho, sorry! That's a fire extinguisher, not your toy rocket — "
    "your dad said he'd light it in the garden, and I've met your dad."
)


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
