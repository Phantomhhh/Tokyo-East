# SPDX-License-Identifier: MIT
"""Verify a subset of the Community Edition ZIPs. Python 3.10+, stdlib only."""
import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def verify(root, require_full, deep):
    lines = (root / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines()
    expected = {}
    for line in lines:
        hit = re.fullmatch(r"([0-9a-f]{64})  (TokyoEast-1\.0-(\d\d)-[A-Za-z]+\.zip)", line)
        if not hit or hit[3] in expected:
            raise ValueError("Bad or duplicate checksum record")
        expected[hit[3]] = hit[2], hit[1]
    if set(expected) != {f"{n:02}" for n in range(12)}:
        raise ValueError("Use the complete v1.0 checksum file, even for a partial download.")
    present = set()
    for key, (name, check) in expected.items():
        f = root / name
        if not f.is_file():
            continue
        if f.is_symlink() or digest(f) != check:
            raise ValueError(f"Digest mismatch or symlink: {name}")
        if deep:
            with zipfile.ZipFile(f) as z:
                bad = z.testzip()
                if bad is not None:
                    raise ValueError(f"ZIP CRC mismatch: {name}")
        print(f"OK  {name}")
        present.add(key)
    if not present:
        raise ValueError("No matching ZIP found. Place original filenames next to SHA256SUMS.txt.")
    if require_full or "09" in present:
        needed = {f"{n:02}" for n in range(10)}
    elif present.intersection({f"{n:02}" for n in range(1, 9)}):
        needed = {"00"}
    else:
        needed = set()
    if needed - present:
        raise ValueError("Missing for selected configuration: " + ", ".join(sorted(needed - present)))
    print(f"Verified {len(present)} package(s). Merge them into one parent folder.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--city", action="store_true", help="Require all ten city ZIPs")
    ap.add_argument("--crc", action="store_true", help="Also read and test every ZIP member")
    opts = ap.parse_args()
    try:
        verify(opts.folder.resolve(), opts.city, opts.crc)
    except (OSError, ValueError, zipfile.BadZipFile) as e:
        print(e, file=sys.stderr)
        sys.exit(1)

