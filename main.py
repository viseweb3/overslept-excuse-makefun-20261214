"""Write the one-line overslept excuse entry for this make.fun bounty."""

import os

ENTRY = (
    "My alarm went off, I negotiated a five-minute extension, and my "
    "dreams charged me three hours in late fees."
)
MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
