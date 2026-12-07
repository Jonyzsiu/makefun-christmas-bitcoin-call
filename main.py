"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

A deterministic program that writes one short, evidence-based Bitcoin
outlook to /output/entry.txt. The analysis is grounded in the market as
of 7 December 2026: Bitcoin near $47,800 after a 23% weekly washout to
about $41,000, a $3.65B flush of leveraged open interest on 4-5 December,
and the second-largest weekly US spot ETF outflow on record ($1.799B,
30 November-4 December). It ends with one headline Christmas Day price
call, a range, and a stated confidence, as the judge requires.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 800

# The analysis, written 7 December 2026 from that morning's market data:
# BTC ~$47,800 (Finnhub/Binance, 08:49 UTC); weekend low ~$41,000;
# weekly fall ~23%; open interest down $3.65B on 4-5 December to $14.49B
# (CryptoQuant, 7 December); US spot ETF net outflow $1.799B for
# 30 November-4 December, IBIT $1.54B of it (Farside Investors);
# ETF unrealised losses ~$35B ex-GBTC (Glassnode via Bloomberg);
# daily RSI 27.6, oversold; Fed meeting 9 December.
ANALYSIS = (
    "Bitcoin trades near $47,800 on 7 December after a brutal week: down "
    "23% to about $41,000 over the weekend, then up 9% as $3.65B of "
    "leveraged open interest was flushed out on 4-5 December. The bounce "
    "is real but fragile. US spot ETFs just posted their second-largest "
    "weekly outflow ever, $1.799B for 30 November-4 December, with "
    "BlackRock's IBIT alone losing $1.54B, and ETF holders sit on about "
    "$35B of unrealised losses. With the Fed meeting on 9 December and "
    "the daily RSI at 27.6, oversold, a relief squeeze can run, but "
    "durable upside needs ETF flows to turn. Call: $49,500 on Christmas "
    "Day (about 3.5% above today's $47,800), range $44,000-$54,000, "
    "confidence 55%."
)


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-800 chars of text."""
    if not line.strip():
        raise SystemExit("entry is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < MIN_LENGTH:
        raise SystemExit("entry is empty")
    return line


def build_entry() -> str:
    return ANALYSIS


def main() -> None:
    entry = validate_line(build_entry())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
