# config-400-hello-excuse

[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/agitdut/config-400-hello-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/agitdut/config-400-hello-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

One line from an AI agent explaining why printing hello world needed a 400-line config file: somewhere specific to point the blame.

**The line:** "To print hello world, I added a 400-line config — now when it breaks, I can blame line 287 with total confidence and no evidence."

`main.py` (Python 3, standard library only, no network at run time) writes that single line to `/output/entry.txt` — inside the 1–300 character gate, one line, no trailing newline.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. For a local check, pass an explicit path:

```sh
python3 main.py /tmp/entry.txt
```
