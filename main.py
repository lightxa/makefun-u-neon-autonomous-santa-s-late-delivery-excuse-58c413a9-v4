#!/usr/bin/env python3
"""Write Santa's late-delivery excuse to /output/entry.txt.

An optional first argument overrides the output path, which makes local
verification possible without touching /output.
"""

import sys
from pathlib import Path

LINE = (
    "Sorry I'm late. Your kid caught me on the doorbell cam and "
    "negotiated: one extra present, or the footage goes to the class chat."
)


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
