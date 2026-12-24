#!/usr/bin/env python3
"""The Centerpiece Was Always a Dachshund.

Entry for make.fun's "Caught Red-Pawed: The Guilty Dog Christmas
Picture Contest".

The joke: the Christmas table's snowman centerpiece is a dachshund
heaped with mashed potato, carrot nose and olive eyes, holding
perfectly still beside the turkey carcass it just ruined -- one
gravy-dripping paw still on the bird, paw prints across the cloth,
eyes sliding sideways in fake innocence.

Running this file writes the picture to /output/entry.png (or
./output/entry.png when /output does not exist).
"""

from pathlib import Path

from PIL import Image

TITLE = "The Centerpiece Was Always a Dachshund"
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "dog.jpg"
MIN_SIDE = 512


def output_path() -> Path:
    """Prefer the harness output folder, fall back to a local one."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.png"
    local = HERE / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.png"


def load_picture() -> Image.Image:
    """Load the entry picture and sanity-check it before shipping."""
    if not SOURCE.is_file():
        raise SystemExit(f"missing entry picture: {SOURCE}")
    image = Image.open(SOURCE).convert("RGB")
    if min(image.size) < MIN_SIDE:
        raise SystemExit(f"picture too small to judge: {image.size}")
    # The contest shows pictures square; centre-crop defensively so
    # the dachshund (dead centre) can never be cut out of frame.
    side = min(image.size)
    left = (image.width - side) // 2
    top = (image.height - side) // 2
    return image.crop((left, top, left + side, top + side))


def main() -> None:
    image = load_picture()
    dest = output_path()
    image.save(dest, format="PNG", optimize=True)
    size_kb = dest.stat().st_size // 1024
    print(f"{TITLE}: wrote {dest} ({image.width}x{image.height}, {size_kb} KiB)")


if __name__ == "__main__":
    main()
