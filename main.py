"""Daily Solana research formula.

A five-step daily routine: pull price, volume, on-chain flows and social
sentiment at 08:00 UTC, score each token on momentum, liquidity and
sentiment shift, flag only the tokens where all three agree and volume
is twice its 7-day median, send one Telegram digest of the top 3 flags,
and log every alert and outcome for a weekly review. Signal, not noise.

Writes the formula to /output/entry.txt for the make.fun bounty. The
bounty gate takes 1-600 characters, so the formula is validated before
it is written: ASCII only, one line, inside the gate.
"""

from pathlib import Path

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

MAX_CHARS = 600
OUT_FILE = Path("/output/entry.txt")


def check_formula(text: str) -> None:
    """Refuse a formula the bounty gate would reject."""
    if not text or text.strip() != text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def save_formula(text: str) -> Path:
    """Validate the formula, write it to the output file, return the path."""
    check_formula(text)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    return OUT_FILE


def main() -> None:
    save_formula(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
