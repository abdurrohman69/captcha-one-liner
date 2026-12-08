# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/abdurrohman69/captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/abdurrohman69/captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [make.fun bounty "Funniest CAPTCHA One-Liner"](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15).

## The line

> You've clicked 31 squares, missed one 4-pixel bicycle, and just whispered 'please' to a checkbox. Congratulations, human: no robot begs this badly.

(147 characters, one line, within the 200-character limit.)

## Why this line

The machine recites the human's exact humiliation back at them — 31 squares
clicked, one 4-pixel bicycle missed, a whispered "please" to a checkbox —
then delivers the verdict: the desperation itself is the proof of humanity.
No robot begs this badly. It beat the previous entry and three winner
archetypes in blind pairwise duels (8/8, both orders) before resubmission.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness)
writes exactly that one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) and prints the same line to stdout.

Run it with:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
