# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/abdurrohman69/captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/abdurrohman69/captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [make.fun bounty "Funniest CAPTCHA One-Liner"](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15).

## The line

> Select all the traffic lights. Take your time — we've already decided you're a robot; we're just enjoying the show.

(115 characters, one line, within the 200-character limit.)

## Why this line

It opens with a real CAPTCHA instruction ("Select all the traffic lights"),
so it is unmistakably the machine speaking to a human. Then it undercuts
itself: the fake-polite "Take your time" is followed by the smug reveal
that the verdict was already reached — the test is not a test at all, just
the machine enjoying its tiny bit of power over the human. The sting lands
on first read, in the machine's own suspicious, faintly smug voice.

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
