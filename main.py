"""Sum of squares of the even integers on one line.

Reads the one .in file in MAKEFUN_INPUT_DIR (default /input) and writes
the answer to the matching .out file in MAKEFUN_OUTPUT_DIR (default
/output). Integers may have up to 1,000 digits, so exact Python ints are
used; odd tokens are skipped by their last digit before any conversion.
"""
import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    total = sum(int(t) ** 2 for t in tokens if t[-1] in b"02468")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
