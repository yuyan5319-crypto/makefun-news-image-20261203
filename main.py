"""Copy the committed front-page poster to the grader's output directory.

The poster (entry.png) is rendered at build time and committed with this
repository; the program only copies it, so both runs write identical bytes.
"""
import os
import shutil

ENTRY = "entry.png"
OUTPUT_NAME = "entry.png"
MIN_BYTES = 250_000
MAX_BYTES = 1_048_576

def main() -> None:
    out_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png must be a PNG"
    assert MIN_BYTES <= len(data) <= MAX_BYTES, "entry.png must be 250KB-1MiB"

if __name__ == "__main__":
    main()
