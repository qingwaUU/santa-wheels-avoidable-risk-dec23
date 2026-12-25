"""Paid in Mince Pies

One-line entry for Santa's funniest excuse for the wrong gift.
Att3 keeps att2's winning skeleton — flustered spoken Santa, a concrete
physical swap, a family member, and a closing twist that confesses the
swap was deliberate — with a fresh combination: ear defenders instead of
a drum kit, Grandma's mince-pie bribe, and Santa's verdict on the kid's
practising.
"""

import os

ENTRY = (
    "Ho ho, sorry! Those are ear defenders, not your drum kit — "
    "Grandma slipped me two mince pies, and I've heard you practise."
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
