"""Bitcoin Closing Price on 7 December — a make.fun price-call entry.

The program writes a single short text to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output): one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December, plus
one sentence of concrete reasoning behind that number. Nothing else.
"""

import os

CALL = (
    "BTC closes 7 December at $44,218, as the dead-cat bounce stalls "
    "under $46,800 and stop-loss flow beneath the $45,000 shelf drags "
    "the daily close down to the next support."
)


def main():
    # Gate: UTF-8 text of 1..240 chars holding exactly one price call.
    if not 1 <= len(CALL) <= 240:
        raise SystemExit(f"call length {len(CALL)} outside the gate")
    if CALL.count("$44,218") != 1:
        raise SystemExit("the entry must carry the $44,218 call exactly once")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
