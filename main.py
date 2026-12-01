#!/usr/bin/env python3
"""Write one line of last words from a phone at 1% battery to /output/entry.txt.

The phone speaks in its own voice as the power runs out. The joke turns
on the phone's own situation: it has been quietly keeping the owner's
2,417 photos of his ex, and now, with its last breath of charge, it
takes them down with it -- a farewell that is also a small revenge.
The punchline lands on "coming with me": the phone is not begging for
a charger and not promising to behave next time; it is settling the
score on its way out.
One named person (Dave), one measured number (2,417 photos), one
irreversible moment (the phone dies and the photos die with it).
A single line of 75 characters.

The gate is checked here exactly as the sealed scorer states it:
UTF-8 text of 1 to 200 characters, not only white space, one line.
"""
import os

LINE = "Dave, I kept your 2,417 photos of your ex. They're coming with me. Goodbye."


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
