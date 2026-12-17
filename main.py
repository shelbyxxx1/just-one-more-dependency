"""Write the one-line dependency excuse for the make.fun entry."""

import os
from pathlib import Path

LINE = (
    "I only need it for one boolean; "
    "the 212 grandchildren are emotional support."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
