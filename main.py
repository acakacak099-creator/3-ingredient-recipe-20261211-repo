#!/usr/bin/env python3
"""Write the one-line recipe entry to /output/entry.txt.

The output is a fixed string, so repeated runs are byte-identical.
"""

import os
from pathlib import Path

ENTRY = (
    "Slice 1kg potatoes paper-thin, layer with 300ml double cream and "
    "2 grated garlic cloves; bake at 180°C 45 min until golden, "
    "lace-crisp — silky French bistro."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
