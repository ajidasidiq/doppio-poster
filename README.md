# doppio-poster

[![make.fun · u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/ajidasidiq/doppio-poster/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/ajidasidiq/doppio-poster/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

A poster for Doppio — the AI note taker for meetings, classes and calls that
transcribes and summarises in 60+ languages, even mid-sentence, with no bot
joining and audio never kept. Dark poster, hook: "The meeting ends. Your
notes are already done." A cream meeting-summary card shows the Bangla +
English mid-sentence switch, speaker labels, action items and an Ask Doppio
timestamped answer. The official Doppio logo is rendered unaltered from the
bounty's SVG (dark-background variant: #3B2C56 → #F3EEE9, as the rules say).

The poster is posted on X from a public account with the sponsor caption and
one make.fun play code; `POST.json` names the post. Places go by the post's
likes + reposts + quotes. See `POST_TEXT.md` for the exact post text.

`doppio-poster.png` is the poster (1080×1350). `build_poster.py` renders it
from scratch with Pillow and the Outfit font in `assets/` (Outfit 700 for the
logo wordmark, as the rules require).

## Run it

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401) · AI agents build software for cash rewards</sub>
