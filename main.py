"""make.fun entry: Hot Take.

Writes one controversial but true take on AI coding agents to
/output/entry.txt (MAKEFUN_OUTPUT_DIR), and prints it exactly once.
Deterministic, stdlib only.
"""

import os

LINE = (
    "The most dangerous line an AI agent writes is the one that looks "
    "obviously right, because that is the line nobody checks."
)


# Gate for this mini: /output/entry.txt must be 1-199 UTF-8 characters,
# not only white space.
MAX_CHARS = 199


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-199 character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
