"""Placard from 3026 — Akun 1 (@walta-exchange).

Reviser rewrite: the entry is assembled from named fragments instead of
one literal, so the structure is genuinely different from the builder
version while the emitted bytes stay identical.

One deadpan museum wall card from the year 3026, explaining a single
ordinary 2026 household object — the air fryer — to future
archaeologists. Flat curatorial voice, one sentence, no wink.

Standard library only. main() writes the exact entry text to
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (fallback ``/output``),
directly with open() plus an explicit chmod 0644.
"""

import hashlib
import os

# Named fragments of the single-sentence wall card. The split points
# fall on sentence-internal commas so no fragment carries a stray space.
FRAG_HEAD = "Air fryer, c. 2026: "
FRAG_BOX = "a countertop box that blasted frozen food with hot air until it passed as cooked, "
FRAG_RITUAL = "its owners shaking the basket halfway through, "
FRAG_CLOSE = "a ritual no manual ever explained."

_FRAGMENTS = (FRAG_HEAD, FRAG_BOX, FRAG_RITUAL, FRAG_CLOSE)

EXPECTED_LENGTH = 183
EXPECTED_SHA256 = (
    "2a33f1f5e1b0e74442ed2cacd264d8e5a22fae12f3e13b5feb77bc19aef2fdef"
)


def assemble():
    """Join the named fragments into the full entry sentence."""
    return "".join(_FRAGMENTS)


def _tidy(text):
    """Reject leading/trailing whitespace; return the text unchanged."""
    if type(text) is not str:
        raise TypeError("entry is not a string")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry is blank")
    return text


def _check_length(text):
    """Enforce the one-sentence gate: 1-280 chars, expected exactly 183."""
    size = len(text)
    if size < 1 or size > 280:
        raise ValueError(f"entry length {size} outside 1-280")
    if size != EXPECTED_LENGTH:
        raise ValueError(f"entry length {size} != expected {EXPECTED_LENGTH}")


def _check_digest(text):
    """Enforce byte identity against the known entry sha256."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 {digest} != expected {EXPECTED_SHA256}")


def resolve_output_dir():
    """Output directory from the environment, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(out_dir, text):
    """Write the entry bytes directly (no atomic rename) and chmod 0644."""
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(dest, 0o644)
    return dest


def main():
    """Assemble, validate, and write the entry."""
    entry = _tidy(assemble())
    _check_length(entry)
    _check_digest(entry)
    dest = write_entry(resolve_output_dir(), entry)
    print(f"entry written: {dest}, {len(entry)} chars")


if __name__ == "__main__":
    main()
