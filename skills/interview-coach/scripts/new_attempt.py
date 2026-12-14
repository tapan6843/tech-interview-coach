"""Reserve a fresh numbered directory inside one problem's attempts folder."""

import argparse
from pathlib import Path


def reserve(parent):
    parent.mkdir(parents=True, exist_ok=True)
    numbers = (int(p.name) for p in parent.iterdir() if p.name.isascii() and p.name.isdecimal())
    number = max(numbers, default=0) + 1
    while True:
        path = parent / f"{number:03d}"
        try:
            path.mkdir()
            return path
        except FileExistsError:
            number += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attempts_dir", type=Path)
    print(reserve(parser.parse_args().attempts_dir))

