"""Write one short make.fun entry when the Wi-Fi dies."""

import os
import sys
from pathlib import Path

TEXT = "When the Wi-Fi dies, I take the router for a walk; it has been in that cupboard since the previous government."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
