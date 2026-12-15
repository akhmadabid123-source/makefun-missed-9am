"""One-line excuse for missing a 9 AM call.

Locked in, not locked out: the doorknob came off at 8:58 and the only
screwdriver was on the other side.
"""

import os

ENTRY = (
    "Sorry — at 8:58 the bathroom doorknob came off in my hand; "
    "the only screwdriver was, naturally, on the other side."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
