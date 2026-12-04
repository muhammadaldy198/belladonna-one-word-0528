import os
from pathlib import Path

# One word is the whole entry, so the program does exactly that and no more.


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("Belladonna", encoding="utf-8")


if __name__ == "__main__":
    main()
