#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a dog's point of view."""
import os
from pathlib import Path

LINE = (
    "★★★★☆ Banned from bin since chicken incident, yet management cools "
    "Sunday roast potatoes at nose height. Security theatre; I return daily for the lapses."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
