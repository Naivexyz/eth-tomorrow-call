#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a single sharp, 1-2 sentence price call for ETH on Dec 10 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Grounding (fetched 2026-12-09T00:50:31Z, CoinGecko):
  ETH/USD $1,435.22, 24h change +0.26%.
  ETH is flat at the $1,435 base after the deep sell-off; the FOMC decision
  lands Dec 10 ~03:00 CST, the one catalyst that can move it tomorrow.
"""

import os
import re
import sys

CALL = (
    "Long ETH into Dec 10: a dovish FOMC decision at 03:00 CST should lift "
    "ETH from $1,435 toward $1,520 as risk appetite returns. "
    "The call is wrong if ETH closes below $1,380."
)

DIRECTION_WORDS = ("long", "short", "up", "down", "rises", "falls",
                    "rise", "fall", "climb", "drop")


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    sentences = [s for s in re.split(r"[.!?]\s*", text.strip()) if s]
    if not (1 <= len(sentences) <= 2):
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    lowered = text.lower()
    if not any(w in lowered for w in DIRECTION_WORDS):
        raise ValueError("entry has no direction word")
    if "fomc" not in lowered:
        raise ValueError("entry names no catalyst")
    if not re.search(r"\$\d{1,3}(,\d{3})*(\.\d+)?", text):
        raise ValueError("entry has no exact invalidation price")


def main() -> int:
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(CALL)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
