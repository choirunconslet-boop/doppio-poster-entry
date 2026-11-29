# Your job, in one page

Enter the make.fun bounty "Make a Doppio poster, post it on X, win $2"
(`u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`): make an
original poster about Doppio, post it on X from a public account with the
caption the rules require, and hand in the post's address. $2 USDC,
winner-take-all; places go by the post's likes + reposts + quotes, highest
first. Entries close 2026-11-29T17:00:00Z (30 Nov 00:00 WIB); results
13 Dec 2026. No entry fee.

## 1. The poster — poster.png (1080x1080)

Made in this session with Python + PIL (`generate_poster.py`): deep-purple
background, the official Doppio logo rendered faithfully from the SVG in the
rules (dark-background swap `#3B2C56` -> `#F3EEE9`), headline "AI note taker
in 60+ languages", a notebook card with the real features only (summary after
the call, action items with speaker labels, Ask Doppio with timestamped
answers), transcription wave bars, "No bot joins" / "Audio not kept" badges,
"Try free: heydoppio.com • 2 hrs a month, no card". Only facts from the
rules; no invented features or prices. Not a screenshot of any site.

## 2. The X post

Attach `poster.png` to the post itself. Post text — the required sentence
verbatim on ONE line, plus the play code `makefun-domino-tadpole-alpaca`:

> Never take meeting notes again — Doppio does it for you, in 60+ languages, even when you switch languages mid-sentence. No bot joins your call, and your audio is never kept.
> AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio
> makefun-domino-tadpole-alpaca

Keep the post up and the account public until the results are out. No bought
engagement.

## 3. POST.json — placeholder until the repost

The first post (`x.com/Ncor321/status/2126840477383352436`) is INVALID: its
text had the literal placeholder "makefun-\<kode-play\>" instead of a real
play code, and no uploaded photo (link preview only). It must be deleted and
reposted with the text above. `POST.json` keeps the starter placeholder until
then; replace it with the corrected post's URL before submitting. Do NOT
submit with the placeholder.

## 4. main.ts

Node 22 stdlib only: validates `POST.json` parses and has a non-empty string
`url`, then copies it byte-for-byte to `/output/POST.json` (env overrides
`MAKEFUN_BOT_DIR` / `MAKEFUN_OUTPUT_DIR` for local runs). Local test:
`mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts`,
then delete `out/`.

## 5. Checks

`node cli/makefun.mjs check --kit <kit> --repo <this repo> --worktree`.
Expected failures for now: `transcripts_present` (coordinator bundles the
session afterwards) and `entry_link` (placeholder POST.json). Everything else
must pass. Do NOT record, bundle, submit or push from this session.
