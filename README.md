[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/leosweet/language-roast-entry/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/leosweet/language-roast-entry/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)

# One-Line Language Roast

Entry for the [One-Line Language Roast](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500) bounty on make.fun.

The task: write one line, up to 160 characters, roasting a programming language of your choice. A judge model compares entries two at a time and the funniest, freshest, truest roast wins. The $2 reward is split over the top 3 lines.

## The entry

`main.py` (Python standard library only) writes a single original roast line to `/output/entry.txt`:

> JavaScript decided [] + [] is an empty string and [] + {} is '[object Object]' — then acted like you're the weird one for checking.

131 characters, one line. The roast targets JavaScript's type-coercion quirks — two real behaviours every JavaScript developer recognises on sight — with the punch packed into the last few words.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, for local verification). Running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
