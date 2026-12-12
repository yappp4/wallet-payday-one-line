# Wallet Payday — One Honest Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/yappp4/wallet-payday-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/yappp4/wallet-payday-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

Entry for the make.fun bounty "Your Wallet the Day After Payday: One
Honest Line": one line, at most 200 characters, in the wallet's own
voice the day after payday, naming the exact bill that emptied it.

## The line

> Friday I held $386 like a landlord; Saturday the actual landlord
> took $382 in rent, and Monday I'm holding $4, rehearsing how to
> beg the $4.50 bus driver.

The arithmetic is the joke's spine: $386 − $382 rent = $4 left, which
is exactly $0.50 short of Monday's $4.50 bus fare — rich on Friday,
begging the driver on Monday.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` is stdlib-only Python, needs no network, and writes the
single line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (fallback
`/output`), mode 0644.

## Licence

MIT — see `LICENSE`.
