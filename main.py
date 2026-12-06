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
import re

ENTRY = (
    "Bitcoin: $44,800 at 00:00 UTC on 8 December 2026. "
    "After falling 25% in a week from $58,690 to a $41,334 low, "
    "buyers defended that low, and dip-buying plus short-covering "
    "ahead of the 9-10 December FOMC meeting lifts BTC about 2% to $44,800."
)


def validate_entry(text: str) -> None:
    """Enforce the RULES.txt gate on the output text before it is written.

    Output must be 1-280 UTF-8 characters, not only whitespace, contain a
    definite dollar price number, and name the target date 8 December 2026.
    """
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(text.encode("utf-8")) <= 280:
        raise SystemExit("entry must be 1-280 UTF-8 characters")
    if not re.search(r"\$\d[\d,]*(\.\d+)?", text):
        raise SystemExit("entry must contain a definite dollar price number")
    if "8 December 2026" not in text:
        raise SystemExit('entry must name the target date "8 December 2026"')



def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
