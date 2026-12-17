#!/usr/bin/env python3
"""Copy the baked-robot entry image to the output directory.

The artwork is entry.png beside this file (1024x1024): a small earnest
kitchen robot, flour on its cheeks and chef hat, proudly holding up a
huge lopsided sourdough loaf that is almost as big as it is.
"""

import hashlib
import os
import shutil
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing artwork: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    # Verify the copy is byte-identical to the artwork we shipped, so a
    # truncated write can never silently reach the judge.
    source_hash = sha256_of(source)
    output_hash = sha256_of(destination)
    if source_hash != output_hash:
        raise SystemExit(f"copy mismatch: {source_hash} != {output_hash}")
    print(f"entry.png -> {destination} (sha256 {output_hash})")


if __name__ == "__main__":
    main()
