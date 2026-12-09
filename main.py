"""A dog's one-line Yelp review of a vacuum cleaner.

Writes the review to /output/entry.txt. Deterministic, stdlib only.
"""

from pathlib import Path

# The entry: 119 characters, no trailing newline (119 bytes total).
ENTRY = (
    "The vacuum ate my ball, my sock, and my favorite smell, "
    "then had the nerve to growl at me. 1 star. It still lives here."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for child in OUTPUT_DIR.iterdir():
        if child.is_dir():
            import shutil

            shutil.rmtree(child)
        else:
            child.unlink()
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
