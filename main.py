"""The Microwave's Best Excuse entry for @syukuran.

Writes one excuse line to /output/entry.txt.

The excuse: the microwave spun the food faithfully for three minutes,
heating was extra, and the leftovers have been taking its warmth for
granted. It stays squarely on the brief (cold food, plate turning the
whole time), speaks in the appliance's own deadpan voice, and turns a
malfunction into a billing dispute: rotation was delivered in full,
warmth was apparently a favour all along, and the leftovers are the
ungrateful party. The nerve is in the accounting, not in any wacky
detour, so the line lands in one read.

Deterministic: a constant line, no input, no network, no randomness.
main() checks the gate (UTF-8, 1-280 characters, one non-blank line)
before writing exactly those bytes, no trailing newline, then reads
the file back and compares.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I spun it faithfully for three minutes; heating was extra, and "
    "frankly, your leftovers have been taking my warmth for granted."
)
MAX_CHARS = 280


def gate_ok(text: str) -> bool:
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    return "\n" not in text and "\r" not in text


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    print(f"entry.txt: {len(ENTRY)} chars, readback ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
