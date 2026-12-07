"""Christmas Day Bitcoin Call entry.

Writes the BTC outlook and Christmas Day 2026 price call to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output). Pure standard library,
fully deterministic: the text is fixed, no clock, no randomness, no
network, no reads outside this file.
"""

import os

ENTRY = (
    "BTC ~$46,250 on 7 Dec, +6.26% in a day after a weekend low of $40,953. "
    "The ~20% slide since 3 Dec came from AI encryption-crack fears; "
    "OpenAI and Anthropic saying no immediate threat sparked the rebound. "
    "Flows say distribution: spot ETFs lost $1.4B in four sessions "
    "(-$715.6M on 3 Dec, IBIT -$420.4M) after a record -$6.2B November; "
    "assets $56.0B vs $104.7B on 22 Oct. "
    "Whales sold ~40,000 BTC in a week; balances +20,505 BTC to ~1.32M. "
    "A 9 Dec Fed hike is priced 100% (25bp, 91.8%); the April 2024 "
    "halving's 12-18 month peak window has passed. "
    "Funding is near neutral (Binance 7-day +5.3%); thin Christmas "
    "liquidity cuts both ways. "
    "Call: BTC $48,000 on Christmas Day 2026, range $42,000-$54,000, "
    "confidence 55%. "
    "Wrong if ETF outflows top $500M a day again or a fresh encryption "
    "scare breaks $40,953."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    if not (1 <= len(text) <= 800) or not text.strip():
        raise SystemExit("entry must be 1-800 non-blank characters")
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    # Verify what landed on disk is exactly what was intended.
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise SystemExit("entry.txt differs from the intended text")


if __name__ == "__main__":
    main()
