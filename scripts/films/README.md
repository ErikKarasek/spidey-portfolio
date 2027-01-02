# Card films

Ten to fourteen seconds of the real app per project: its own interface filmed close up, a moving camera, a cursor and
three short subtitles. Silent, no title cards, no end cards.

1. **Capture.** `capture/*.cjs` opens a build of each app in headless Chrome and saves still screens to `shots/` and
   frame by frame sequences to `seq/`, next to where the elements were (`boxes.json`). Run them from an empty folder
   outside the repo, with `PW` set to a `playwright-core` install and `DEV` to the folder with the project checkouts.
   Everything personal is mocked: the amounts, companies and names in the films are made up.
2. **Cut.** `films.py` holds each film's camera moves, clicks and subtitles, `kit.py` the tools they use, and `build.sh`
   renders them. `job_tracker.py` is the first film and still has its own cutter.

| Film | Footage |
| --- | --- |
| subscription-tracker, github-reels, nexus-grind, wisp-studio, wisp-link, lol-stats, automation | `sub`, `reels`, `snap` + `nx`, `ws`, `wl`, `lol`, `tg` |
| wisp, wisp-buddy | `serve.mjs <checkout> <port> <cache>` first (1431, 1432), then `wisp`, `buddy` |
| monster-watch | `mwseq`, from the live site |
| nexus-grind-mobile | screenshots of the release build in the iOS Simulator, filled by `seed.py` |
| rust-sql-engine, tiny-lm | typed out from real sessions, text in `films.py` and `data/` |

Clutch is the exception: it is drawn, because filming it needs a hand in front of the camera. The footage is not in the
repo.
