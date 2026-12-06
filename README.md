# Sunday 6 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/mlzl1426/makefun-news-image-1206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/mlzl1426/makefun-news-image-1206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One 1024×1024 front page summing up Sunday 6 December 2026: 36 dated,
sourced stories across 6 continents and 14 regions — 3 hero scenes,
9 pictured scenes, a world map with event dots, a December 2026
date-check calendar, and a 24-story ledger.

Top stories: Israel says Hamas military chief Nafez Sbeih was killed in
Gaza City (Reuters); Gadi Eisenkot faces a midnight deadline to form a
government (Reuters/AP); five tankers burn east of the Strait of Hormuz
(Al Jazeera/UKMTO); The Gambia's marble count puts Barrow at 49.9%
(Alkamba Times/Reuters); a 2,000-kg car bomb at Pakistan's Reko Diq
mine (Reuters); Hadjar's maiden F1 pole for the Abu Dhabi finale
(Formula 1); the MH370 search resumes (Reuters); a deep M5.6 Java quake
(USGS).

`main.ts` (Node standard library only) copies `entry.png` to the output
folder; two runs write identical bytes. `render.py` is the deterministic
Pillow script that drew the page — fixed data, fixed geometry, no clock,
no randomness.

Run locally: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
