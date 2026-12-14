"""Loaf Achieved — heroic hoist variant.

Copies the finished artwork beside this file to the competition
output path so the judge receives exactly the picture we approved.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    artwork = here / "artwork.png"
    if not artwork.is_file():
        raise SystemExit(f"missing artwork: {artwork}")

    # Fail loudly rather than ship a picture the gate would reject:
    # a real PNG signature and at most one mebibyte on disk.
    with artwork.open("rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("artwork.png is not a PNG file")
    if artwork.stat().st_size > 1024 * 1024:
        raise SystemExit("artwork.png exceeds the 1 MiB gate")

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        shutil.copyfile(artwork, destination)
    except OSError:
        destination = Path.cwd() / "entry.png"
        shutil.copyfile(artwork, destination)

    print(f"Loaf achieved: wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
