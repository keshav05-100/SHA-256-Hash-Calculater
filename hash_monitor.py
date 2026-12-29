#!/usr/bin/env python3
"""Print the SHA-256 hash of every file in test_folder."""
import hashlib
from pathlib import Path

TEST_FOLDER = Path(__file__).resolve().parent / "test_folder"


def hash_file(path):
    """Return the SHA-256 hash of a file, or None if it can't be read."""
    sha = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(4096):   # read 4 KB at a time
                sha.update(chunk)
    except OSError as error:               # missing, no permission, etc.
        print(f"ERROR  {path.name}: {error.strerror}")
        return None
    return sha.hexdigest()


def main():
    try:
        files = sorted(p for p in TEST_FOLDER.iterdir() if not p.is_dir())
    except OSError as error:
        print(f"ERROR  cannot open {TEST_FOLDER}: {error.strerror}")
        return

    for path in files:
        digest = hash_file(path)
        if digest:
            print(f"{digest}  {path.name}")


if __name__ == "__main__":
    main()
