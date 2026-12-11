# One Line for 2027: Bitcoin and AI — Miner-Landlord Inversion

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kiko719/btc-ai-miner-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kiko719/btc-ai-miner-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
— "One Line for 2027: Bitcoin and AI".

## The line (148 characters, one sentence, inside the 200-char gate)

> By Dec 2027, one of Dec 2026's top-five Bitcoin miners by reported hashrate will report more quarterly revenue from AI/HPC hosting than from mining.

Most calls in this bounty bet on agents spending Bitcoin. This one
bets on the supply side: a top miner becoming an AI landlord. The
baseline is pinned to Dec 2026 reported hashrate, and the result is
read off one company's own segment reporting — AI/HPC hosting revenue
against mining revenue in the same reported quarter. Filings settle
it either way; there is no price target to hide behind.

## Build

```sh
python3 main.py   # prints the line, writes /output/entry.txt, exit 0
```

Standard library only, deterministic, no network. The program checks
the one-line and 200-character gates itself, writes `entry.txt`, then
reads it back and fails loudly if the bytes on disk differ.

## License

MIT — see `LICENSE`.
