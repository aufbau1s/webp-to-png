"""Convert an image to a PNG beside the source file.

This script is designed to be launched by the Windows Explorer context menu.
"""

from __future__ import annotations

import ctypes
import sys
from pathlib import Path

from PIL import Image, ImageOps


def output_path_for(source: Path) -> Path:
    """Return a non-existing PNG path next to *source*."""
    direct = source.with_suffix(".png")
    if direct != source and not direct.exists():
        return direct

    candidate = source.with_name(f"{source.stem}_converted.png")
    number = 2
    while candidate.exists():
        candidate = source.with_name(f"{source.stem}_converted_{number}.png")
        number += 1
    return candidate


def convert(source: Path) -> Path:
    if not source.is_file():
        raise FileNotFoundError(f"Image not found:\n{source}")

    destination = output_path_for(source)
    with Image.open(source) as opened:
        # Apply camera orientation before discarding EXIF metadata.
        image = ImageOps.exif_transpose(opened)

        # Palette images can carry transparency; RGBA preserves it safely.
        if image.mode == "P" and "transparency" in image.info:
            image = image.convert("RGBA")
        elif image.mode not in ("1", "L", "LA", "P", "RGB", "RGBA", "I", "I;16"):
            image = image.convert("RGBA" if "A" in image.getbands() else "RGB")

        save_options: dict[str, object] = {"format": "PNG", "optimize": True}
        if icc_profile := opened.info.get("icc_profile"):
            save_options["icc_profile"] = icc_profile
        image.save(destination, **save_options)

    return destination


def show_error(message: str) -> None:
    ctypes.windll.user32.MessageBoxW(None, message, "Convert to PNG", 0x10)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        show_error("No image was selected.")
        return 2

    try:
        convert(Path(argv[1]))
    except Exception as exc:  # Explorer needs a visible, user-friendly failure.
        show_error(f"Could not convert the image.\n\n{exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
