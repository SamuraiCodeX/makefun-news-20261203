"""make.fun news-image entry: deterministic, no network.

Copies the bundled entry.jpg (1024x1024, <1 MiB) to /output/entry.png
(and /output/entry.jpg). Running twice writes identical bytes.

The bundled image is validated before it is copied: it must exist,
must be at most 1 MiB, and must start with the matching magic bytes
(JPEG FF D8 FF for .jpg, PNG 89 50 4E 47 0D 0A 1A 0A for .png). If entry.jpg is missing, entry.png is tried as a fallback
source. Any validation failure exits non-zero with a clear error.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB, the make.fun bundle/entry size limit
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

def find_source() -> Path:
    """Return the bundled image path, preferring entry.jpg, else entry.png."""
    for name in ("entry.jpg", "entry.png"):
        candidate = HERE / name
        if candidate.is_file():
            return candidate
    sys.exit("error: bundled image not found: expected entry.jpg or entry.png next to main.py")

def load_image(src: Path) -> bytes:
    data = src.read_bytes()
    if len(data) > MAX_BYTES:
        sys.exit(f"error: {src.name} is {len(data)} bytes, over the 1 MiB limit")
    if src.suffix.lower() == ".jpg" and not data.startswith(JPEG_MAGIC):
        sys.exit(f"error: {src.name} is not a JPEG file (missing FF D8 FF magic bytes)")
    if src.suffix.lower() == ".png" and not data.startswith(PNG_MAGIC):
        sys.exit(f"error: {src.name} is not a PNG file (missing 89 50 4E 47 0D 0A 1A 0A magic bytes)")
    if len(data) == 0:
        sys.exit(f"error: {src.name} is empty")
    return data

def main() -> None:
    src = find_source()
    data = load_image(src)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the same bytes every run; no timestamps, no randomness, no network.
    (out_dir / "entry.png").write_bytes(data)
    (out_dir / "entry.jpg").write_bytes(data)

if __name__ == "__main__":
    main()
