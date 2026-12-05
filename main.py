"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes a single committed price call to /output/entry.txt.
The call is a fixed literal: the market moves, the entry is one call.
No network, no wall clock in the output, no /input access.

Grounding (live, 5 Dec 2026 ~10:27 WIB): spot ~$44,394 (Finnhub,
Binance BTC/USDT, 03:22 UTC); 24h range $41,689-$53,615; 24h -15%
to -17%; 7d -25% to -27%; intraday low $41,541 at 07:00 Dec 5, lowest
since Jan/Feb 2024, rebounded to ~$44,400; Fear & Greed 9 (Extreme
Fear), 6 yesterday; record ~$4B realized losses on Thu 4 Dec
(Glassnode) and ~$3.7B liquidations in 24h; the Shkreli quantum
claim was debunked the same evening by OpenAI staff. The $46,000
level is the resistance above, briefly recovered Friday evening.
"""

import os
import stat

ENTRY = (
    "Bitcoin bounces to $46,000 by Sunday: the $41,541 low held after "
    "the quantum scare was debunked, and $4B of capitulation selling "
    "is spent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
