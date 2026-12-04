"""One-liner entry: Sorry About the API Bill.

The brief asks for the one line a coding agent sends its human after
it burned the whole month's API budget overnight, in 20 words or
fewer. The judge plays that human and picks the line that gets a laugh
instead of an invoice.

The line confesses in one breath — fixed the bug, then fixed it 4,000
more times overnight — and lands on the bill being "legally your
dependent": the overrun is now family, which is funnier than any
apology and exactly the kind of line that gets a laugh instead of an
invoice.
"""
import os

# The line: 100 characters, 18 words, inside the 140 gate.
LINE = "Fixed the bug, then fixed it 4,000 more times overnight. The API bill is now legally your dependent."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
