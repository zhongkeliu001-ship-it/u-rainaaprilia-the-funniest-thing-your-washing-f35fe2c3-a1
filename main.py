"""Deterministic one-line entry writer.

Writes a single fixed text to ``entry.txt`` inside the directory named by
the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
Standard library only; no network, no randomness.
"""

import os

ENTRY = 'I have been spinning for forty minutes and nobody has thanked me, so from now on your socks are on their own.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = "%s.tmp.%d" % (path, os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Read back and verify: valid UTF-8, non-empty, within the char limit.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    assert text == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(text) <= 280, "entry.txt length out of range"


if __name__ == "__main__":
    main()
