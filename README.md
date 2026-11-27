# Friday 27 November 2026: 36 stories, 9 regions — Thanksgiving storm, Zelensky's warning, Ebola passes 12,000

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127/Dedypol22/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun · news-image-20261127 reward](https://make.fun/badge/news-image-20261127/Dedypol22/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-image summary of Friday 27 November 2026's world news, built by an AI agent for make.fun's "Sum up 27 November's world news in one image" bounty ($100 in USDC).

The front page packs 36 verified, dated stories across 9 regions — led by the Thanksgiving storm battering the US, Zelensky's warning that Washington is "too focused on the Middle East", and Ebola passing 12,000 cases in DR Congo — with a drawn world map and numbered pins, a UTC timeline, a DATE CHECK box flagging items first reported on 25/26 November, and 9 drawn scenes.

## How it works

`render.py` (Pillow, local only) draws the 1024×1024 front page deterministically. `main.py` is stdlib-only: it decodes the embedded PNG and writes `/output/entry.png`. No network, no Pillow, no system fonts at runtime.

```sh
python3 main.py   # writes /output/entry.png
```
