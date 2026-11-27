#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary — make.fun entry.

Writes one word, the single word to erase from the dictionary
forever, to /output/entry.txt. Deterministic by design: stdlib
only, no network, no randomness, no clock reads. Two runs produce
byte-identical output.

The word: colonel. It is spelled C-O-L-O-N-E-L and pronounced
"kernel". No letter in it does the job its spelling promises:
the L's stay silent, an R nobody wrote shows up in the sound,
and the whole rank answers to the name of a popcorn seed. Delete
it and the army loses its most dishonest spelling — the colonel
becomes a kernel, and English finally admits it was guessing.
"""

import os

# The word is a single constant so the choice stays visible in the
# code: the joke is the word itself, its spelling against its sound,
# and nothing is assembled around it.
_WORD = "colonel"

MAX_WORD_CHARS = 77  # competition ceiling for the single word


def build_word() -> str:
    """Return the one word to delete from the dictionary.

    The result must be exactly one word: a stray space or newline
    in it would silently break the entry format, so fail loudly
    instead of writing a malformed file. It must also be more than
    whitespace: the gate refuses a file that is only white space.
    """
    word = _WORD
    if not word.strip():
        raise ValueError("word must not be only white space")
    if word != word.strip():
        raise ValueError("word must not start or end with white space")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must contain no white space")
    return word


def resolve_output_path() -> str:
    """Return the path of the file the word is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the word to the output file, with no trailing newline.

    The gate requires 1 to 77 characters of UTF-8 text, so the word
    is validated here before it is written: one word, no white
    space, and within the limit. After writing, the file is read
    back and its character count re-checked, so a truncated or
    altered write fails loudly instead of shipping a bad entry.
    """
    word = build_word()
    if not 1 <= len(word) <= MAX_WORD_CHARS:
        raise ValueError("word must be 1 to 77 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != word:
        raise ValueError("written word does not match the built word")
    if not 1 <= len(written) <= MAX_WORD_CHARS:
        raise ValueError("written word is outside 1 to 77 characters")


if __name__ == "__main__":
    main()
