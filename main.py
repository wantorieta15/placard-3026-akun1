"""Placard from 3026 — Akun 1 (@walta-exchange).

One deadpan museum wall card from the year 3026, explaining a single
ordinary 2026 household object — the air fryer — to future
archaeologists. Flat curatorial voice, one sentence, no wink.

Standard library only. main() writes the exact entry text to
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (fallback ``/output``),
directly with open() plus an explicit chmod 0644.
"""

import os

_ENTRY = (
    "Air fryer, c. 2026: a countertop box that blasted frozen food with "
    "hot air until it passed as cooked, its owners shaking the basket "
    "halfway through, a ritual no manual ever explained."
)


def build_entry():
    """Return the entry text, validated against the gate (1-280 chars)."""
    text = _ENTRY
    if type(text) is not str:
        raise TypeError("entry is not a string")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is blank")
    if text != stripped:
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) < 1 or len(text) > 280:
        raise ValueError("entry length %d outside 1-280" % len(text))
    if text.count("c. 2026:") != 1:
        raise ValueError("entry lost its museum date stamp")
    return text


def main():
    """Write the entry bytes to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(dest, 0o644)
    print("entry written: %s, %d chars" % (dest, len(entry)))


if __name__ == "__main__":
    main()
