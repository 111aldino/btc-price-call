"""Bitcoin Price Call entry: write one <=280-char forecast to /output/entry.txt.

Forecast built 4 Dec 2026 from live Kraken/Bitstamp/Coinbase spot (~$52,200,
-12% 24h), 3 Dec capitulation low $50,732, intraday low $51,659, $55,000
supply, and Fear & Greed 6 (Extreme Fear).
"""

import os

TEXT = (
    "$54,200 at 21:00 WIB (14:00 UTC) 5 Dec 2026. BTC crashed -12% to a $50,732 low "
    "on 3 Dec (Fear & Greed 6); spot $52,200 holds above $51,659. A +3.8% relief "
    "bounce lands at $54,200, just under $55,000 supply. Below $50,732 the call "
    "fails toward $48,000."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280 and TEXT.strip(), "entry text out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
