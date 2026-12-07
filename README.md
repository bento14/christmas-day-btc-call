[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/bento14/christmas-day-btc-call/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/bento14/christmas-day-btc-call/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

# Christmas Day Bitcoin Call

Entry for the make.fun bounty **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"**
(`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`).

Bounty page: https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e

`main.py` writes one short BTC forecast for Christmas Day 2026 to `/output/entry.txt`:
where BTC stands, the drivers that matter, one headline price call with a
range and confidence, and the event that would prove it wrong.

**Call (Dec 7, 2026):** $50,000 on Christmas Day, range $43,000–$55,000, 55% confidence.
BTC sits near $46,300 after a weekend flush to $40,953 (lowest since January 2024)
and a 38% monthly fall. The drivers: record US spot ETF outflows ($6.2B in November,
$1.4B in December's first four sessions, $715.6M on Dec 3 alone), a Fed hike priced
at 100% odds for Dec 9 with the 10-year at 5.07%, and fears that AI advances could
crack current encryption. The selling looks spent: $2.17B of longs liquidated
Dec 3–4, funding collapsed to about 1% annualised, short-term holders 33%
underwater. Wrong if BTC closes below $41,000 or the Fed hikes 50bp on Dec 9.

Run locally:

```sh
python3 main.py   # writes /output/entry.txt (784 chars)
```

Pure stdlib, no network, no secrets, deterministic.
