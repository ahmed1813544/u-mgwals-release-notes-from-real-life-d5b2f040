"""Release Notes From Real Life — entry program.

Writes a single brutally honest changelog line (at most 160 characters)
for an everyday human habit to /output/entry.txt.
"""

import os

ENTRY = (
    "v1.9.4: Snooze presses reduced from 9 to 7 per morning. "
    "The remaining 7 are now officially a feature."
)


def main() -> None:
    # The gate requires UTF-8 text of 1 to 160 characters, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-160 chars, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
