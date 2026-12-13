"""Your Wallet's One-Line Yelp Review of Your Spending — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "1 star. He checks me 40 times a day, feeds me once a month, on payday, then spends $212 on a chair for a cat he doesn't own. I am not a wallet; I am a witness."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
