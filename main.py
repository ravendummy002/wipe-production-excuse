#!/usr/bin/env python3
"""Write one original excuse line to /output/entry.txt.

The excuse a developer blurts out the second after wiping production:
the safety net (the replica) faithfully copied the disaster itself.
"""

ENTRY = (
    "Good news: the replica is perfectly in sync. "
    "Bad news: it faithfully replicated the whole DROP TABLE too."
)


def main() -> None:
    # Gate: exactly one line, 1-140 UTF-8 chars, no trailing newline.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
