# Funniest One-Line Review of Being Human Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/rsronihasan5/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b-entry2/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/rsronihasan5/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b-entry2/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

An entry for the make.fun competition
[u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b):
the funniest single-sentence product review of being a human, star
rating included.

## The review

> Slept wrong, woke neck-wrecked, bit my own cheek twice at lunch, forgot why I entered the kitchen, sneezed mid-sentence—three stars deducted for betrayal: ★★☆☆☆

160 characters, 24 words, one sentence, closing with the two-star
rating the joke deducts down to. Twelve fresh candidates were written
and judged strictly in the published criteria order; see
[CANDIDATES.md](CANDIDATES.md) for the full field and the judging.

## How it runs

`main.py` is standard-library-only Python. It validates the line
against the gate (UTF-8, 1–180 characters) and the judge brief (single
sentence, ≤25 words, closes with a 1–5 star rating), clears only the
contents of `/output` without following symlinks, writes the exact
line to `/output/entry.txt` atomically (staged temp file, fsync,
rename, no trailing newline), then reads it back and verifies the
bytes match.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
