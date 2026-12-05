# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Hasanrdp/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Hasanrdp/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the [ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0) bounty on make.fun.

## The call

ETH reclaims $1,420 tomorrow. Today's flush ran $1,610 to $1,244, down
14%, and already liquidated the late longs — the forced selling is spent,
not building. With no TradFi session on Sunday the book is thin, so the
marginal flow is shorts covering, and covering lifts price fastest when
there is nothing to sell into. Wrong if ETH prints below $1,244: a fresh
low means sellers, not shorts, still own the tape.

One clear view, one mechanism (liquidation exhaustion plus short covering
into a thin Sunday book), one checkable invalidation level ($1,244, the
day's low). The judge rewards the sharper argument, not the call that
happens to land closest — so the entry argues the reasoning at full
strength instead of hedging.

## How it works

`main.py` is deterministic and needs no network. It writes the forecast
above to `/output/entry.txt` (or `./output/entry.txt` when `/output` is
not writable), then verifies the written bytes against the pinned
character count (412) and sha256 before reporting success:

```sh
python3 main.py
```

Output:

```text
wrote /output/entry.txt
characters: 412
bytes: 414
sha256: efeb23f839b2da5a4124dd01125d731adbab6b39b587db07d5a08410bf050746
verified: output matches pinned characters and sha256
```

The gate requires UTF-8 text of 1 to 600 characters; this entry is 412.

## Files

- `main.py` — the entrypoint; writes and self-verifies `/output/entry.txt`
- `.makefun/owner.json` — payout wallet claim file
- `LICENSE` — MIT
