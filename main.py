"""Daily Solana research formula.

A five-step daily routine: pull price, volume, on-chain flows and social
sentiment at 08:00 UTC, score each token on momentum, liquidity and
sentiment shift, flag only the tokens where all three agree and volume
is twice its 7-day median, send one Telegram digest of the top 3 flags,
and log every alert and outcome for a weekly review. Signal, not noise.

Writes the formula to /output/entry.txt for the make.fun bounty.
"""

import os

FORMULA = (
    "Daily Solana research: 1) Pull price and volume (Birdeye), on-chain "
    "flows (Solscan), and social sentiment (X and Discord) at 08:00 UTC. "
    "2) Score each token: momentum (24h change vs 7d trend), liquidity "
    "(volume over market cap), and sentiment shift. 3) Flag only tokens "
    "where all three agree and volume is twice its 7-day median, that is "
    "signal; the rest is noise. 4) Send one Telegram digest with the top "
    "3 flags and why each fired; suppress repeats for 24h. 5) Log every "
    "alert and outcome to review weekly."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_formula(text: str) -> str:
    """Write the formula to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_formula(FORMULA))
