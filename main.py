"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

One short story, built to be seen: a lighthouse keeper who spent
forty-one years believing her light talked to the sea, and the
night she learns who was really answering. The program writes
exactly that story to /output/entry.txt. Pass a path as the first
argument to write somewhere else instead, which is handy for a
local dry run.
"""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "Every evening at six, the lighthouse on the cliff blinked twice, "
    "paused, then blinked twice again. The town said it was a warning "
    "for ships. Mara, who polished its lens for forty-one years, knew "
    "better. The light was the lighthouse talking to the sea, and the "
    "sea always answered, one wave higher than the last. On her final "
    "night before retirement, Mara climbed the stairs with a thermos of "
    "tea and waited. At six, the light blinked twice. The sea rose, "
    "higher than she had ever seen, and for the first time, it blinked "
    "back: a fishing boat far out, its lamp flashing twice, paused, "
    "twice again. Mara laughed until she cried. Forty-one years, and "
    "the sea had been answering a fisherman who thought the lighthouse "
    "was flirting with him. She left the thermos on the lens-room floor, "
    "walked down all 214 steps, and waved at the boat until it "
    "disappeared. The next morning, the lighthouse blinked twice, "
    "paused, twice again, and somewhere out at sea, someone blinked back."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 969 characters, inside the 1-1000 character gate.


def build_entry() -> str:
    """Return the entry text, enforcing the character gate."""
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-1000")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main(argv: list[str]) -> None:
    text = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main(sys.argv)
