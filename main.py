#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""
import os

ENTRY = "You have the exact energy of someone who always lets people merge in traffic, and I hope the universe pays you back in green lights."


def main() -> None:
    text = ENTRY.strip()
    # One sentence only: exactly one terminal full stop, no links, no wallet.
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text and not text.isspace(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
