"""Make.fun Picture Contest Entry: "Innocent Cat, Guilty Sofa".

Composition Choices:
1. Instant thumbnail readability via complementary color contrast: a bright
   orange ginger tabby cat and shed orange fur tufts are set against a deep
   navy-blue woven linen sofa so every clue pops even at small sizes.
2. Asymmetric comedic split in a single cohesive 1:1 frame (no text, captions,
   or collage): the devastated sofa dominates the left and center while the
   cat sits bolt upright in the right foreground.
3. Maximum deadpan contrast between expression and evidence: the cat faces
   the camera with huge, glossy, wide-eyed innocence, yet one front paw still
   has a claw hooked into a loose navy thread pulled from the shredded armrest.
4. Layered visual storytelling clues reward a second glance: a deep cat-shaped
   curled dent lined with orange fur in the seat cushion, fresh claw tears
   exposing white stuffing, a toppled fur-dusted throw cushion, and loose fur
   tufts scattered across the oak floor.
5. Clean natural daylight from a side window and an uncluttered cream wall
   keep focus locked tightly on the punchline without visual noise.
"""

from __future__ import annotations

import os
import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_SIZE_BYTES = 1024 * 1024  # 1 MiB
MAX_DIMENSION = 1024


def validate_png(path: Path) -> tuple[int, int, int]:
    """Validate PNG signature, square dimensions (<=1024), and 1 MiB size limit."""
    if not path.is_file():
        raise FileNotFoundError(f"PNG file not found: {path}")

    size = path.stat().st_size
    assert 0 < size <= MAX_SIZE_BYTES, (
        f"PNG size out of bounds: {size} bytes (max {MAX_SIZE_BYTES})"
    )

    with path.open("rb") as fh:
        header = fh.read(24)
    assert len(header) == 24 and header[:8] == PNG_SIGNATURE, (
        f"Invalid PNG signature in {path}: {header[:8]!r}"
    )
    assert header[12:16] == b"IHDR", f"Missing IHDR chunk in {path}"
    width, height = struct.unpack(">II", header[16:24])
    assert width == height and 1 <= width <= MAX_DIMENSION, (
        f"Expected square PNG <= {MAX_DIMENSION}x{MAX_DIMENSION}, got {width}x{height}"
    )
    return size, width, height


def main() -> None:
    """Copy entry.png next to this script into MAKEFUN_OUTPUT_DIR or /output."""
    script_dir = Path(__file__).resolve().parent
    src_path = script_dir / "entry.png"
    src_size, _, _ = validate_png(src_path)

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(output_dir_env) if output_dir_env else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    dst_path = output_dir / "entry.png"
    if src_path.resolve() != dst_path.resolve():
        shutil.copy2(src_path, dst_path)

    dst_size, _, _ = validate_png(dst_path)
    assert dst_size == src_size, (
        f"Copied size mismatch: source {src_size} bytes vs output {dst_size} bytes"
    )


if __name__ == "__main__":
    main()
