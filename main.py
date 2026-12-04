"""make.fun news-image entry: deterministic, no network.

Copies the bundled entry.jpg (1024x1024, <1 MiB) to /output/entry.png
(and /output/entry.jpg). Running twice writes identical bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.jpg"

def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SRC.read_bytes()
    # Write the same bytes every run; no timestamps, no randomness, no network.
    (out_dir / "entry.png").write_bytes(data)
    (out_dir / "entry.jpg").write_bytes(data)

if __name__ == "__main__":
    main()
