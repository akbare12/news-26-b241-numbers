#!/usr/bin/env python3
"""Entry point for news-image-20261126 (b241, Trio A, numbers variant).

Copies the pre-rendered front page ``entry.png`` from this repository
into the grader's output directory. Standard library only: no Pillow,
no numpy, no network. The image itself is rendered at build time by
``gen.py`` (Pillow) and committed to the repository; this program only
moves the bytes, so it runs identically in the grader's stdlib-only
sandbox.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py

Output:
    <MAKEFUN_OUTPUT_DIR>/entry.png  (mode 0644, readable by everyone)
"""

import hashlib
import os
import shutil
import sys

# The image shipped in this repository, rendered by gen.py at build time.
ENTRY_NAME = "entry.png"

# Hard size caps from the bounty rules (RULES.txt).
MAX_BYTES = 1048576
MAX_SIDE = 1024

# Expected fingerprint of the shipped image. The copy is verified against
# this hash after writing, so a truncated or corrupted copy fails loudly
# instead of silently reaching the judge.
EXPECTED_SHA256 = (
    "6c1326b59c1fbb81e6d5e13b4e449848edc27abd2362de66377f223e4c432c43"
)


def repo_root():
    """Directory holding this file (the repository root at the commit)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output directory, defaulting to ./out for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    src = os.path.join(repo_root(), ENTRY_NAME)
    if not os.path.isfile(src):
        print("missing %s next to main.py" % ENTRY_NAME, file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB cap" % size,
              file=sys.stderr)
        return 1
    if sha256_of(src) != EXPECTED_SHA256:
        print("entry.png does not match the expected hash", file=sys.stderr)
        return 1
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, ENTRY_NAME)
    # Plain copy: shutil.copyfile keeps the destination readable (0644
    # under a normal umask). Never tempfile.mkstemp + os.replace here:
    # mkstemp makes mode 0600 and the grader cannot read the output.
    # A byte-for-byte copy is deterministic: both grader runs write the
    # same bytes, as the rules require.
    shutil.copyfile(src, dst)
    # Force world-readable mode: the VM's umask (0007) would otherwise
    # leave the copy at 0660 and the grader could not read it.
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != size:
        print("copied size mismatch", file=sys.stderr)
        return 1
    if sha256_of(dst) != EXPECTED_SHA256:
        print("copied hash mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
