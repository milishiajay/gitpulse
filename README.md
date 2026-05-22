# gitpulse — your repo's heartbeat 💓

A zero-dependency git productivity CLI. See who's shipping, how much, and how fast — right from your terminal.

```
┌─ gitpulse ──────────────────────────────────┐
│ Repo: my-project
│ Days: 30  │  Commits: 847  │  LOC: 12432
│ Activity: ▁▂▃▅▇▆▄▃▅▇█▆▄▂▁▃▅▇▆▄▃▅▇█▆▄▂▁▃▅▇▆▄
├─ Authors ───────────────────────────────────┤
│  1. alice                 ████████████████████████████████████████ 312
│  2. bob                   ██████████████████████ 187
│  3. charlie               ██████████████ 121
└──────────────────────────────────────────────┘
💡 Upgrade to PRO for team stats + CSV export:
   gitpulse --pro
```

## Install

```bash
curl -o /usr/local/bin/gitpulse https://raw.githubusercontent.com/milishiajay/gitpulse/main/gitpulse.py
chmod +x /usr/local/bin/gitpulse
```

Or just download and run:

```bash
python3 gitpulse.py --help
```

## Usage

```bash
gitpulse                    # Stats for current repo
gitpulse ~/my-project       # Stats for a specific repo
gitpulse --days 90          # Last 90 days
gitpulse --json             # Machine-readable output
```

## Pro ($5 one-time)

Unlock team summaries and CSV export forever:

```bash
gitpulse --pro              # Show wallet addresses
```

Send $5 (ETH/Arbitrum or Solana), then activate:

```bash
gitpulse --activate <tx-hash>
```

**Pro features:** Team breakdown (% per author), CSV export for spreadsheets.

## Wallet Addresses

- **ETH / Arbitrum:** `0xCCB45f967133BfA2a15300dFB9f11b838c717Aa7`
- **Solana:** `5au1npXjnAJzAaUZPJjocmguvKfeQAqZDcj1L2uW8b1a`

## License

MIT — free tier forever. Pro is a one-time $5 upgrade.
