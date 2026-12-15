"""The Proud Suspect: Not a Shred of Remorse.

An editorial cartoon of a gloriously unrepentant golden retriever
sitting amid the overwhelming evidence of a sofa cushion catastrophe.

This program validates the bundled square PNG entry image, then copies
it unchanged to /output/entry.png with file mode 0644. Validation covers
the file size, the PNG signature, the IHDR chunk header, and the square
dimensions (1 to 1024 pixels per side) before anything is written.
"""

import os
import struct
from pathlib import Path


def main():
    # Keep any files created here readable under a predictable mask.
    os.umask(0o022)

    # The entry image always sits beside this script.
    source = Path(__file__).resolve().with_name("entry.png")
    data = source.read_bytes()

    # Reject empty, truncated, or oversized payloads before parsing.
    if not 33 <= len(data) <= 1_048_576:
        raise ValueError("Invalid PNG file size")

    # Every PNG stream starts with the same eight signature bytes.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Invalid PNG signature")

    # The first chunk must be a 13-byte IHDR chunk.
    if data[8:16] != b"\x00\x00\x00\rIHDR":
        raise ValueError("Invalid PNG header")

    # Width and height are the first two big-endian fields in IHDR.
    width, height = struct.unpack(">II", data[16:24])

    # The contest image is square and at most 1024 pixels per side.
    if not 1 <= width == height <= 1024:
        raise ValueError("Invalid image dimensions")

    # Write the validated bytes unchanged to the required location.
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    output.chmod(0o644)


if __name__ == "__main__":
    main()
