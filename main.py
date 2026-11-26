"""Entry for make.fun bounty: u-brisk-kestrel-93-one-line-one-minute-the-vending-376bbeee.

Writes one text (1-200 characters) to /output/entry.txt. The text below is the entry.
"""
import os

TEXT = "I have kept the same forty-three snacks for a year. You are the first thing I have wanted to give away."


def write_entry(text, limit):
    text = text.strip()
    assert 1 <= len(text) <= limit, f"length {len(text)} outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} characters")


write_entry(TEXT, 200)
