import hashlib
import sys
import tempfile
from pathlib import Path


def sha256_file(path):
    """Hash a file in 64 KB chunks, so large files don't fill up RAM."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def bits_changed(hex1, hex2):
    """Count how many of the 256 bits differ between two hashes."""
    return bin(int(hex1, 16) ^ int(hex2, 16)).count("1")


def demo():
    with tempfile.TemporaryDirectory() as folder:
        original = Path(folder) / "original.txt"
        modified = Path(folder) / "modified.txt"

        original.write_bytes(b"Transfer Rs 1000 to A\n")
        modified.write_bytes(b"Transfer Rs 9000 to A\n")  # one character changed

        h1 = sha256_file(original)
        h2 = sha256_file(modified)

        print("Original :", original.read_text().strip())
        print("SHA-256  :", h1)
        print()
        print("Modified :", modified.read_text().strip())
        print("SHA-256  :", h2)
        print()
        diff = bits_changed(h1, h2)
        print(f"Bits changed: {diff} of 256 ({diff / 256:.1%})")
        print("Integrity check:", "PASS" if h1 == h2 else "FAIL - file was altered")


def main():
    if len(sys.argv) == 1:
        demo()
        return

    failed = False
    for name in sys.argv[1:]:
        try:
            print(f"{sha256_file(name)}  {name}")
        except OSError as e:
            print(f"Cannot read {name}: {e.strerror}", file=sys.stderr)
            failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
