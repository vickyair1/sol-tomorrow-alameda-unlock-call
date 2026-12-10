"""SOL Tomorrow: The Sharpest One-Line Call — push entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD close call
for tomorrow plus the single catalyst behind it.

Call logic: Alameda's 637,000 SOL unlocks at 00:00 UTC. The estate
seller has to move that supply through a thin book, so the sale sweeps
the stacked long stops at $60.00, $58.88 and $58.34 in sequence. Each
swept stop adds forced selling into the same thin bids, which carries
the close below the last stop to $57.92. The call is wrong above
$63.27, the level the whole bearish structure depends on.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $57.92: Alameda's 637,000 SOL unlocks "
    "00:00 UTC; its seller must sweep $60.00, $58.88, $58.34 stops "
    "in thin bids — wrong above $63.27."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
