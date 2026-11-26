"""Entry for make.fun bounty: u-brisk-kestrel-93-one-line-one-minute-the-vending-376bbeee.

Writes one text (1-200 characters) to /output/entry.txt.
No network. Deterministic: the text below IS the entry.
"""
import os

TEXT = """I have kept the same forty-three snacks for a year. You are the first thing I have wanted to give away."""


def main():
    os.makedirs("/output", exist_ok=True)
    text = TEXT.strip()
    n = len(text)
    assert 1 <= n <= 200, f"length {n} outside the gate"
    assert text.strip(), "text is only white space"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {n} characters")


if __name__ == "__main__":
    main()
