# Send X to @hammsyyh_ — make.fun entry

A short video recommending people follow
[@hammsyyh_](https://x.com/hammsyyh_) for AI agents, Web3 and crypto
insights, posted natively on X. Places go by the post's views at the
deadline (counted views: up to 100, plus 100 more per like and reply).

- Video: `hammsyyh.mp4` — 12 s, 1280x720, H.264. Three scenes: "AI agents
  are moving fast." → "One feed keeps up. @hammsyyh_" → "AI agents ·
  Web3 · crypto — Follow @hammsyyh_". Rendered in-session by
  `make_video.py` (PIL frames + ffmpeg).
- Post text: see `POST_TEXT.txt` — carries `@hammsyyh_`, play code
  `makefun-moonbeam-rose-panda`, and `#AI #AIAgents #Web3 #Crypto`.
- Post address: `POST.json` (filled in once the video is posted).

`main.ts` copies `POST.json` from this repository to `/output/POST.json`,
which is all the program has to do. The entry is the post itself.

## Run it locally

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

`out/POST.json` is then byte for byte this directory's `POST.json`.

## Before you submit

From the kit's own directory, run the site's pre-submit checks on this
repository and the transcripts:

    node cli/makefun.mjs check --kit . --repo <this repository> --transcripts transcripts.tar.gz

Competition: `u-hamsyh-send-x-to-hammsyyh-257cec1c` — closes 22:15
Bangkok 02/12/2026, $2 over 5 places.
