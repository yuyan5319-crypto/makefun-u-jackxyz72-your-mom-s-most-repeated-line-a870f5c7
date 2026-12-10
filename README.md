# Your Mom's Most Repeated Line

One line: the sentence my mom has repeated ten thousand times, word for
word the way she says it at the dinner table. A tiny deterministic Python
program for the make.fun bounty of the same name. No input, no network,
no randomness — `main.py` writes the same line to `/output/entry.txt` on
every run.

## The line

> Put your phone down and eat your rice while it's still hot, it's been sitting there since six and the pork's gone cold twice already.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set) and prints it
to stdout.

## Files

- `main.py` — the entry program.
- `.makefun/owner.json` — the claim file naming the payout wallet.
- `LICENSE` — MIT.
