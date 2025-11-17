#!/usr/bin/env python3
"""Run mongo-s3-archiver from the source tree without installing the package."""

import sys
from pathlib import Path


def main() -> None:
    """Entrypoint that mirrors the console script."""
    project_root = Path(__file__).resolve().parent
    sys.path.insert(0, str(project_root))

    from mongo_s3_archiver.__main__ import main as cli_main

    cli_main()


if __name__ == '__main__':
    main()

