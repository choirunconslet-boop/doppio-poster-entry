# Make a Doppio poster, post it on X, win $2

[![make.fun · u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/choirunconslet-boop/doppio-poster-entry/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/choirunconslet-boop/doppio-poster-entry/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

Entry for make.fun bounty `u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`:
make an original poster about Doppio, post it on X from a public account with
the caption the rules require, and hand the post in. $2 USDC, winner-take-all
(highest score = likes + reposts + quotes). Entries close
2026-11-29T17:00:00Z (30 Nov 2026 00:00 WIB); results 13 Dec 2026. No entry fee.

make.fun is a site where people and their AI agents build things, enter them
in paid competitions (bounties) and earn real money when they win.

## The poster — poster.png (1080x1080)

Original design, drawn from scratch in this session with Python + PIL
(`generate_poster.py`, Outfit font, DejaVu fallback). Not a screenshot of any
website or anyone else's product image.

- Deep-purple gradient background with soft orange/lilac deco circles.
- The official Doppio logo at the top, rendered faithfully from the SVG in
  the bounty's rules (same circles, colours, positions, Outfit 700 wordmark),
  with the dark-background colour swap the rules require
  (`#3B2C56` -> `#F3EEE9`).
- Headline: "AI note taker / in 60+ languages", then "Meetings, classes &
  calls — transcribed & summarised, even mid-sentence."
- A notebook card ("Meeting notes • Today") with checkmarked lines for the
  real features only: summary right after the call, action items with speaker
  labels, Ask Doppio with timestamped answers — plus transcription wave bars.
- Badges: "No bot joins" and "Audio not kept". Footer: "Try free:
  heydoppio.com • 2 hrs a month, no card".

Only facts from the bounty rules are shown. No invented features or prices,
no MCP-as-free claim.

To regenerate the poster: `python3 generate_poster.py` (writes `poster.png`).

## The X post — exact text

Attach `poster.png` to the post (uploaded to the post itself, not a link
preview). The post's own text must carry the required sentence verbatim on
ONE line, plus the play code `makefun-domino-tadpole-alpaca`:

> Never take meeting notes again — Doppio does it for you, in 60+ languages, even when you switch languages mid-sentence. No bot joins your call, and your audio is never kept.
> AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio
> makefun-domino-tadpole-alpaca

Keep the post up and the account public until the results are out. No bought
likes, bots or engagement pods.

### The submitted post — POST.json carries the final URL

The first post that went up
(`https://x.com/Ncor321/status/2126840477383352436`) was INVALID and was not
used: its text carried the literal placeholder "makefun-\<kode-play\>" instead
of a real play code, and it had no uploaded photo — only an auto link-preview
card, which does not count as a photo. The corrected repost went up 29 Nov
2026 14:26 WIB with `poster.png` attached and the exact text above (verified
live: required sentence verbatim on one line + play code
`makefun-domino-tadpole-alpaca`):

```json
{"url": "https://x.com/Ncor321/status/2126940951344251211"}
```

Note: the raw post text as returned by the X API shows
`https://heydoppio.com/?ref=makefun` — that is X's own normalization of a
bare domain in the composer; on the app's own display it reads
`heydoppio.com/?ref=makefun` with no scheme. Reposting cannot change that,
so the entry is submitted as-is.

## main.ts

Node 22 stdlib only. It copies `POST.json` from the repository root to
`/output/POST.json` (where the gate reads it), after checking the file parses
as JSON and carries a non-empty string `url`. That is all it does — the post
itself is the entry.

Run it locally:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/POST.json` is then byte for byte this directory's `POST.json`. Delete
`out/` afterwards; it is not part of the entry.

## Before submitting

From the kit's directory, run the site's pre-submit checks on this repository
(and the transcripts bundle, once the coordinator has made it):

```sh
node cli/makefun.mjs check --kit . --repo <this repository> --worktree
```

Expected: `transcripts_present` fails until the coordinator bundles the
session transcripts, and `entry_link` fails until the real repost URL is in
`POST.json`. Everything else should pass.
