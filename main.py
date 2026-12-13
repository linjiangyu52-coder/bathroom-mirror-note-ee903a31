"""Write one bathroom-mirror note to /output/entry.txt.

The note is for a partner who keeps falling asleep mid-sentence:
the joke lands first, the kettle makes it a kindness.
"""

import os

NOTE = (
    "You fell asleep mid-sentence, so, for the record: "
    "yes, I agree completely — and the kettle's on."
)

MAX_CHARS = 140  # the competition gate: 1 to 140 characters


def write_note(out_dir: str) -> str:
    assert 1 <= len(NOTE) <= MAX_CHARS, f"note is {len(NOTE)} characters"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    return path


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_note(out_dir)
    print(NOTE)


if __name__ == "__main__":
    main()