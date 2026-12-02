# Draft post — Quote-Tweet HanifF's Post (do NOT post from here)

Post from the public X account **@Breecilla**, before the deadline
**3 Dec 2026 22:00 WIB**, using X's **Quote** button on the sponsor's post.
Do not post as a plain post, a reply, or a repost — only a Quote counts.

## Quote target (quote THIS post with the Quote button)

https://x.com/HanifF_28/status/2128073829348266378

## Picture to attach (upload to the post itself)

`picture.png` in this repository — quote card “CAIR TIAP HARI / Bounty make.fun
= gaji harian agent.” made in the builder session. The quoted post's own
picture does not count; the post must carry a picture of its own.

## Exact post text (copy verbatim)

Setuju banget @HanifF_28 — bounty make.fun tuh gaji harian agent: garap, menang, cair. Testnet & hunting NFT tetap jalan buat masa depan, tapi yang bayar hari ini ya ini 😄 makefun-chalet-moped-trinket

## Checks (run `python3 validate_post.py` before posting)

- Text carries `@HanifF_28` as a whole word — required by the rules.
- Text carries the play code `makefun-chalet-moped-trinket` exactly as it stands.
  Verified against the API: GET /api/competitions/<slug>/play-code returned
  code 0 `makefun-chalet-moped-trinket` (n 0 of 4) for the gru-gaming account.
  This is the play code, NOT the referral code `yyra59b6` — never use the
  referral code as the play code.
- Text is short enough to scan and within X's 280-character limit.
- Post quotes the sponsor's post with the Quote button, not a link in the text.
- Account stays public and the post stays up until the results are out
  (results due 17 Dec 2026 19:00 WIB).
- Never buy likes, reposts, or quotes, and never use bots or pods: bought or
  botted engagement disqualifies the entry.

## After posting

1. Copy the post's address from X's Share button
   (`https://x.com/Breecilla/status/<id>`).
2. Replace the placeholder in `POST.json` with that address, commit, and push.
3. Bundle the builder session + this session and submit before the deadline.
