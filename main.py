#!/usr/bin/env python3
"""Write the 4 December 2026 world-news front page to /output/entry.png.

The front page image (entry.png, rendered by GPT from 36 stories first
reported on 4 December 2026 and checked against the story list) ships in
this repository. This program only copies that image to the output path
the competition reads. It uses nothing but the Python standard library,
takes no network access, and writes the same bytes on every run.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
DEFAULT_OUTPUT = Path("/output") / IMAGE_NAME


def build_parser():
    parser = argparse.ArgumentParser(
        description="Copy the news front page image to the output path."
    )
    parser.add_argument(
        "--out",
        default=str(DEFAULT_OUTPUT),
        help="where to write the image (default: /output/entry.png)",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="print nothing on success",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print(f"missing input image: {source}", file=sys.stderr)
        return 1
    dest = Path(args.out)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    if dest.stat().st_size != source.stat().st_size:
        print(f"copy incomplete: {dest}", file=sys.stderr)
        return 1
    if not args.quiet:
        print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
