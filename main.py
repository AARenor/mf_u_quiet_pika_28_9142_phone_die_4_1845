"""Write the one-line joke for make.fun."""

import os
from pathlib import Path

TEXT = "At 1% my phone asked me to confirm it was still me. I wasn't."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
