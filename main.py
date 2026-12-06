#!/usr/bin/env python3
"""Call the Bitcoin number — program/v1 entry.

Writes one Bitcoin price call to /output/entry.txt: a definite price for
00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Basis (live prices fetched at build time, 2026-12-06 ~08:42 UTC):
  - CoinGecko BTC/USD: $43,921
  - Coinbase BTC-USD spot: $43,906.90
  - Kraken XBT/USD last: $43,912.70 (24h high $44,516.40, 24h low $42,500.10)
  - CoinGecko 7-day chart: week opened ~$58,690, 7d low $41,334, now $43,921
    -> a ~25% weekly decline with the $41,334 low defended.
Call: $44,800 (+2.0% from the ~$43,900 basis), a modest bounce as dip-buyers
and short-covering act ahead of the 9-10 December FOMC meeting.

Pure standard library only; fully deterministic — the output is a fixed
string, identical on every run.
"""

import os

ENTRY = (
    "Bitcoin: $44,800 at 00:00 UTC on 8 December 2026. "
    "After falling 25% in a week from $58,690 to a $41,334 low, "
    "buyers defended that low, and dip-buying plus short-covering "
    "ahead of the 9-10 December FOMC meeting lifts BTC about 2% to $44,800."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
