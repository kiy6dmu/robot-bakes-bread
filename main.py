"""Write the entry picture to /output/entry.png.

The picture: a tiny, earnest kitchen robot dusted in flour, proudly
holding up a hilariously lopsided sourdough loaf bigger than itself.
It is a 1024x1024 PNG (428,354 bytes), embedded base64 in
image_data.py so the program needs only the standard library and no
network.
"""

import base64
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from image_data import IMAGE_PNG_BASE64


def main() -> None:
    png = base64.b64decode(IMAGE_PNG_BASE64)
    assert png.startswith(b"\x89PNG\r\n\x1a\n"), "embedded data is not a PNG"
    assert len(png) <= 1_048_576, "entry.png must be at most 1 MiB"
    width = int.from_bytes(png[16:20], "big")
    height = int.from_bytes(png[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(png)


if __name__ == "__main__":
    main()
