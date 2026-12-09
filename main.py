"""Out-of-office one-liner entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""

LINE = "Away until Monday — my dog is covering my inbox. So far he's only learned 'woof,' which covers most replies."


def main():
    import os

    # Gate self-check: the scorer accepts 1-120 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid line.
    assert 1 <= len(LINE) <= 120, "line outside the 1-120 character gate"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
