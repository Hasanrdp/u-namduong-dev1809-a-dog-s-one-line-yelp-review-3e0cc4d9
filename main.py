"""A Dog's One-Line Yelp Review: the vacuum, reviewed by a dog.

The program writes exactly one line to /output/entry.txt: a Yelp review
of the household vacuum, written in one dog's voice. The vacuum ate the
dog's ball, sock and favourite smell, growled back when barked at, and
still lives in the house -- which is the whole grievance, and the reason
for the one star.
"""

import hashlib
import os
import sys

# The pinned review line: 119 bytes, no trailing newline.
LINE = "The vacuum ate my ball, my sock, and my favorite smell, then had the nerve to growl at me. 1 star. It still lives here."

EXPECTED_SHA256 = "bccff41d20b29e8f80b113ac308da36b10cd7f2ba561ab2fd0352e821dbd3609"
EXPECTED_BYTES = 119


def prepare_output_dir(path):
    """Ensure the output directory exists and is empty.

    Never remove the directory itself: on the grader /output may be a
    bind mount, and removing it fails with EBUSY. Empty its contents
    instead, so repeated runs stay deterministic.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            for root, dirs, files in os.walk(target, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(target)
        else:
            os.remove(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    prepare_output_dir(out_dir)
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, want {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch: review line changed", file=sys.stderr)
        return 1
    if not (1 <= len(data) <= 200):
        print("gate: entry must be 1 to 200 characters", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote entry.txt ({len(data)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
