"""One-Star Reviews of Planet Earth entry: a one-line 1-star review.

Writes the review to /output/entry.txt (UTF-8, 1-159 chars, one line).
Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

LINE = (
    "One star. Sold as a blue planet, but 70% is water you can't drink, "
    "the land is either on fire or underwater, and the locals charge "
    "rent for the lot."
)


def main() -> None:
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, must be 1-159"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert "\n" not in text and text.endswith("."), "entry must be one line ending with a period"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
