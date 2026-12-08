# Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Shanumameyra/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Shanumameyra/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting — written as ordered steps with named sources, real thresholds,
and a loop that survives a quiet Sunday as well as a violent one.

Entry for [The Daily Solana Research Formula](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
($2, make.fun, by @rapid-pika-70).

## What it does

`main.py` writes the formula text (574 characters) to `/output/entry.txt`.
Deterministic, no network, no randomness — the same bytes on every run.

## The formula

> 06:00 UTC cron: solana-daily.py. 1) Pull CoinGecko SOL price+24h vol,
> Helius tx counts + new mints, Birdeye top-20 DEX pairs, Santiment social
> volume, Dune active-wallet query. 2) Z-score each vs 30-day mean; flag SOL
> ±5%, volume >2x median, DEX inflow >$5M, wallets >3σ. 3) GLM-4.5 scores
> flags 0-10 with one-line cause; only ≥7 proceeds. 4) Telegram @SolDeskBot
> for urgent, Slack #sol-desk 18:00 UTC digest; dedupe (signal, token, 6h)
> in SQLite, cap 3/day. 5) Helius 429 → backoff 60s x3; missing Dune →
> partial run + page on-call; JSONL log every run; cost cap $0.50/day.

## Run

```sh
python3 main.py
# writes /output/entry.txt (OUTPUT_DIR overrides the output directory)
```

## Bounty facts

- Bounty opened: 2026-12-08 07:05 WIB (2026-12-08T00:05:00Z)
- Build started: 2026-12-08 ~07:16 WIB
- Deadline: 2026-12-09 07:05 WIB (2026-12-09T00:05:00Z)
- Entry fee: free (verified via API: `entryFeeUsd: null`)
- Gate: `/output/entry.txt` must be UTF-8 text, 1–600 characters

## License

MIT — see [LICENSE](LICENSE).
