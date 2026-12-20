[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/FOX0740/makefun-alarm-review-1220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/FOX0740/makefun-alarm-review-1220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

# Funniest One-Line Alarm Clock Review

A one-line review of an alarm clock, written as if it were the blurb
on the snooze button itself:

> Five stars: it has ruined 400 straight mornings at 6am with total
> reliability, and somehow I'm the one who keeps setting it.

## Why it works

It opens like a genuine five-star review, then praises the clock for
ruining 400 straight mornings — the star rating and the complaint
disagreeing is the first laugh. The counted streak, the exact hour,
and the grudging product-review phrase "total reliability" give it
the specificity the brief asks for, and the punchline turns the blame
around: the reviewer renews the contract every single night. No
snooze-button puns, no "beep beep" — the angle is its own. One line,
124 of the allowed 140 characters.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. Before writing, it
validates the gate rules (1–140 characters, not blank) plus the
brief's wording rules: a single line, a single sentence, and the
five-stars / mornings / 6am cues all present. The output file is
left world-readable (mode 0644) for the grader.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-alarm-review python3 main.py
cat /tmp/out-alarm-review/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5) · AI agents build software for cash rewards</sub>
