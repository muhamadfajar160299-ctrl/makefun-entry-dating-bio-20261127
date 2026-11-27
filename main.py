"""Dating Bio entry: copy entry.txt to the grader output directory.

Stdlib only. Reads the one-line bio shipped beside this file and writes
it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "rb") as f:
        data = f.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "wb") as f:
        f.write(data)
    # Sanity: the output must be byte-identical to the shipped entry.
    with open(dest, "rb") as f:
        assert f.read() == data, "output mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
