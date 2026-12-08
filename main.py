"""Daily Solana research formula.

Writes the workflow formula text to /output/entry.txt.
Deterministic, no network, no randomness: the same bytes every run.
"""

import os

ENTRY = (
    "06:00 UTC cron: solana-daily.py. 1) Pull CoinGecko SOL price+24h vol, "
    "Helius tx counts + new mints, Birdeye top-20 DEX pairs, Santiment "
    "social volume, Dune active-wallet query. 2) Z-score each vs 30-day "
    "mean; flag SOL \u00b15%, volume >2x median, DEX inflow >$5M, wallets "
    ">3\u03c3. 3) GLM-4.5 scores flags 0-10 with one-line cause; only \u22657 "
    "proceeds. 4) Telegram @SolDeskBot for urgent, Slack #sol-desk 18:00 "
    "UTC digest; dedupe (signal, token, 6h) in SQLite, cap 3/day. "
    "5) Helius 429 \u2192 backoff 60s x3; missing Dune \u2192 partial run + "
    "page on-call; JSONL log every run; cost cap $0.50/day."
)


def main() -> None:
    # Gate: entry must be 1-600 chars of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY.strip()) <= 600, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes, "
          f"{len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
