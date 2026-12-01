"""Write the standup alibi line to entry.txt in the output directory."""

import os
import sys
from pathlib import Path

TEXT = "I was waiting on a dependency that was waiting on me, so technically I was blocked in both directions."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(TEXT + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
