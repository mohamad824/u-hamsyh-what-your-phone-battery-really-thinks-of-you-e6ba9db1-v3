[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mohamad824/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-v3/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mohamad824/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-v3/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

# Still Hungry at 3%

Entry for the make.fun competition "What Your Phone Battery Really Thinks
of You Wins" (variant 3, a fresh angle: the group-chat lunch decision
that never gets made).

## The line

> I'm at 3% because fourteen adults spent my last 20% failing to choose
> lunch, and you're still hungry.

18 words, 101 characters, one sentence. The battery states its charge
in the first three words, blames a specific everyday scene everyone has
lived through — a long thread of adults unable to pick where to eat —
and lands on the owner still being hungry after the whole charge was
spent deciding nothing.

## How it runs

`main.py` (Python 3, no dependencies) validates the line against the
competition gate (single line, at most 25 words, 1–200 characters,
non-blank UTF-8), then writes it to `/output/entry.txt` when that
directory exists, otherwise to `entry.txt` in the working directory.
Output is deterministic across runs.

## Development note

The first draft ran to 26 words and failed the built-in gate check;
the final wording cuts seven words via contractions and by dropping
"group chat" and "lunch spot", keeping only setup and punchline.

## License

MIT — see `LICENSE`.
