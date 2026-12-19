"""Inspect one cover without changing it. Exit 1 on ratio mismatch, 2 on error."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


def inspect_cover(path, ratio):
    a, b = map(int, ratio.split(":"))
    if min(a, b) <= 0:
        raise ValueError("Ratio must be positive")
    with Image.open(path) as image:
        image.load()
        width, height = image.size
        if image.getexif().get(274) in (5, 6, 7, 8):
            width, height = height, width
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            digest.update(chunk)
    return dict(width=width, height=height, requested_ratio=ratio,
                exact_ratio=width * b == height * a, sha256=digest.hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--ratio", required=True, help="W:H")
    args = parser.parse_args()
    try:
        result = inspect_cover(args.image, args.ratio)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
    print(json.dumps(result))
    raise SystemExit(0 if result["exact_ratio"] else 1)
