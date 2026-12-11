"""Write the one-line entry to the output directory."""

import os
from pathlib import Path

ENTRY = "By Dec 31, 2027, at least one AI agent will publicly lose more than $1,000 in Bitcoin fees and slippage trading autonomously on-chain, with no human approving trades."

def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
