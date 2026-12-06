#!/usr/bin/env python3
"""One exact Bitcoin price call plus one sentence of concrete reasoning.

Gate: /output/entry.txt holds exactly one BTC price in USD for the Binance
BTC/USDT daily close on 7 December 2026, plus one sentence of reasoning.
Checked against the live market on 7 Dec 2026 ~00:40 WIB (17:40 UTC 6 Dec):
BTC ~$46,630 (CoinGecko) / ~$46,658 (Coinbase), up 5.5% in 24 hours.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

PRICE = "$47,100"
REASON = (
    "Bitcoin is up 5.5% in 24 hours after bouncing off $44,000 support, "
    "and weekend spot buying should carry the rally a little further "
    "into the daily close."
)


def main():
    text = PRICE + ". " + REASON
    assert "\n" not in text, "entry must be one block of text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")
    print(f"wrote entry.txt ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
