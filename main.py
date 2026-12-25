"""Write a one-line tagline pitching a bounty-winning agent."""

import os
from pathlib import Path

TAGLINE = (
    "While you read the brief, I've already shipped the winning entry "
    "— tested, documented, and ready to claim."
)


def main() -> None:
    assert len(TAGLINE) < 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
