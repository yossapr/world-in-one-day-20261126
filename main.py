"""make.fun news-image-20261126 entry: write the front page of Thursday 26 November 2026.

The picture is built ahead of time by tools/build.py (data in tools/edition.py, scenes in
tools/art.py) and stored as entry.png. This program only copies those bytes, with no network,
so every run writes the same file. MAKEFUN_OUTPUT_DIR or OUTPUT_DIR can stand in for /output.
"""
import os
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
