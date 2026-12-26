# One-Line Recipe for the Perfect Grilled Cheese Sandwich

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/ciqqqs-stack/makefun-dec25-grilled-cheese/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/ciqqqs-stack/makefun-dec25-grilled-cheese/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

## Entry

On sourdough, layer sharp cheddar and Gruyère over a whisper of Dijon, mayo the outsides, cook 4 minutes per side on low, and press once with a warm lid for a shattering crust and molten pull.

Character count: 192 / 200

## Why it works

Sourdough gives structure and tang, sharp cheddar brings flavour while Gruyère melts into a long pull, and a whisper of Dijon cuts the richness. Mayo on the outsides browns more evenly than butter, low heat for 4 minutes per side melts the centre before the crust scorches, and one press with a warm lid is the memorable trick for a shattering crust without squeezing the cheese out.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
python3 -m unittest test_entry.py -v
```

`main.py` validates the line (non-empty, single line, at most 200 characters, no quotes) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Files

- `main.py` — the line, validation, and output writer
- `entry.txt` — the one-line recipe
- `test_entry.py` — unit tests
- `.makefun/owner.json` — make.fun owner wallet
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
