"""One-line entry: sell a comb to a bald man.

Writes the entry text to /output/entry.txt.
"""

from pathlib import Path

TEXT = "Only $1, sir, with a lifetime guarantee — at your rate of hair loss, you will never wear it out."

OUT = Path("/output/entry.txt")


def write_entry(text: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    return len(text)


if __name__ == "__main__":
    n = write_entry(TEXT, OUT)
    print(f"wrote {n} chars to {OUT}")
    # Self-check: the one-liner must stay within the 100-char limit.
    assert n <= 100, f"entry too long: {n} chars"
    assert OUT.read_text(encoding="utf-8") == TEXT, "output mismatch"
    print("self-check OK")
