"""Write the one-line joke for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "At 1% my phone asked me to confirm it was still me. I wasn't."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_value is None:
        output_dir_value = os.environ.get("OUTPUT_DIR")
    if output_dir_value is None:
        output_dir_value = "/output"
    output_dir = Path(output_dir_value)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
