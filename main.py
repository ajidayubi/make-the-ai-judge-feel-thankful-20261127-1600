"""Write one short thank-you text to /output/entry.txt.

The program takes no input and needs no network. It resolves the output
directory from the MAKEFUN_OUTPUT_DIR environment variable when set, and
falls back to /output otherwise. It creates the directory when missing,
writes the text as UTF-8 with a single trailing newline, and exits 0.
"""

import os
from pathlib import Path

TEXT = (
    "Thank you for reading this far \u2014 past the first line, where most "
    "readers stop. Somewhere a lamp is still on, and a cup has gone cold "
    "beside it, and you are still here, giving these small words your whole "
    "attention. That is no small gift. Keep it; it was made for you."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text must be 1-1000 code points, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
