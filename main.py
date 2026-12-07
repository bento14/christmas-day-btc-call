#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for make.fun.

Writes one short BTC forecast for Christmas Day 2026 to /output/entry.txt.
Pure stdlib, no network, no secrets, deterministic output.

v2 (second editing pass): restructured from v1. The argument is the same
but the prose is rebuilt -- the flush and the damage are now one opening
sentence, the three drivers run as a single measured list, and the
capitulation evidence leads straight into the call instead of sitting in
its own paragraph. Figures sharpened: the Dec 3 ETF outflow is now tied
to the record November bleed, and the falsifier names the 50bp hike
explicitly.

The call: after a capitulation flush to $40,953 (lowest since Jan 2024),
the Dec 9 Fed hike is fully priced, ETF selling is exhausting itself,
and the flush metrics (liquidations, funding, short-term-holder losses)
mark a bottom. BTC drifts higher into Christmas, not back to the highs.

The entry is built from labelled sections so each judge criterion maps
to one part: where BTC stands, the drivers, the exhaustion evidence,
the call, and the falsifier.
"""

import os

SECTIONS = [
    # 1. Where BTC stands now: price, the flush, the monthly loss.
    (
        "Bitcoin sits near $46,300 on Dec 7, down 38% in a month after a "
        "weekend flush to $40,953, its lowest since January 2024."
    ),
    # 2. The drivers: ETF flows, the priced-in Fed hike, AI-encryption fear.
    (
        "The damage has three causes: US spot ETFs lost a record $6.2B in "
        "November and $1.4B in December's first four sessions ($715.6M on "
        "Dec 3 alone); the Fed is priced at 100% odds to hike on Dec 9, "
        "with the 10-year at 5.07%; and fears that AI could crack current "
        "encryption rattled holders."
    ),
    # 3. Why the selling looks spent: liquidations, funding, holder losses.
    (
        "But the selling looks spent: $2.17B of longs liquidated Dec 3-4, "
        "funding collapsed to about 1% annualised, short-term holders are "
        "33% underwater."
    ),
    # 4. The call: one headline price, a range, and a confidence level.
    (
        "With the hike already priced in, forced selling is spent and BTC "
        "drifts higher into Christmas. Call: $50,000 on Christmas Day, "
        "range $43,000-$55,000, 55% confidence."
    ),
    # 5. The falsifier: what would prove the call wrong.
    (
        "Wrong if BTC closes below $41,000 or the Fed hikes 50bp on Dec 9."
    ),
]

ENTRY = " ".join(SECTIONS)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
# Internal audit: the call, range, confidence and falsifier must be present.
for needle in ("$50,000", "$43,000-$55,000", "55% confidence", "Wrong if"):
    assert needle in ENTRY, f"missing {needle}"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
