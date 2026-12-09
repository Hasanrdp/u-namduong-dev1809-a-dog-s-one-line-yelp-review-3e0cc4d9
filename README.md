# A Dog's One-Line Yelp Review: the vacuum

A small program that writes exactly one line: a Yelp review of the
household vacuum, written by a dog. The vacuum ate the dog's ball, its
sock and its favourite smell, growled back when barked at — and still
lives in the house. That last fact is the grievance, and the reason for
the one star.

Entry line (119 bytes):

```
The vacuum ate my ball, my sock, and my favorite smell, then had the nerve to growl at me. 1 star. It still lives here.
```

The program writes it to `/output/entry.txt` with no trailing newline,
deterministically, using only the Python standard library. The line is
pinned inside `main.py` by exact byte count and sha256, and the program
refuses to write anything else.

## Badges

[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/Hasanrdp/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/Hasanrdp/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## License

MIT — see LICENSE.
