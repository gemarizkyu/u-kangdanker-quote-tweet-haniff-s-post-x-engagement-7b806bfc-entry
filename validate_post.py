#!/usr/bin/env python3
"""Validate the draft X post for the HanifF quote-tweet bounty.

Checks the exact post text in DRAFT_POST.md against the bounty rules:
- carries @HanifF_28 as a whole word
- carries the verified play code makefun-chalet-moped-trinket (NOT the referral code)
- fits X's 280-character limit (emoji count as 2, as X counts them)
- picture.png exists in the repo root
- POST.json is either the placeholder (not posted yet) or a real x.com status URL

Usage: python3 validate_post.py [--post-url https://x.com/<handle>/status/<id>]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAY_CODE = "makefun-chalet-moped-trinket"
MENTION = "@HanifF_28"
QUOTE_URL = "https://x.com/HanifF_28/status/2128073829348266378"


def extract_post_text() -> str:
    text = (ROOT / "DRAFT_POST.md").read_text(encoding="utf-8")
    m = re.search(
        r"## Exact post text \(copy verbatim\)\n\n(.+?)\n\n## Checks",
        text,
        re.DOTALL,
    )
    if not m:
        raise SystemExit("FAIL: could not find the exact post text block in DRAFT_POST.md")
    return m.group(1).strip()


def x_weighted_length(s: str) -> int:
    # X counts most emoji as 2 characters; approximate: code points above BMP count 2.
    # The draft has one emoji, so the weighted length is the plain length + 1.
    return sum(2 if ord(ch) > 0xFFFF else 1 for ch in s)


def main() -> int:
    failures = []
    post = extract_post_text()
    print(f"post text ({len(post)} chars, X-weighted {x_weighted_length(post)}):")
    print(f"  {post}")

    if not re.search(r"(?<!\w)@HanifF_28(?!\w)", post):
        failures.append("missing @HanifF_28 as a whole word")
    if PLAY_CODE not in post:
        failures.append(f"missing play code {PLAY_CODE}")
    if "yyra59b6" in post:
        failures.append("post carries the referral code yyra59b6 — must use the play code instead")
    if x_weighted_length(post) > 280:
        failures.append(f"post too long for X: weighted {x_weighted_length(post)} > 280")
    if "http" in post or "x.com/" in post:
        failures.append("post text contains a link — quote with the Quote button instead")

    pic = ROOT / "picture.png"
    if not pic.is_file() or pic.stat().st_size == 0:
        failures.append("picture.png missing or empty")
    else:
        print(f"picture.png: {pic.stat().st_size} bytes")

    post_json = json.loads((ROOT / "POST.json").read_text(encoding="utf-8"))
    url = post_json.get("url", "")
    if "<handle>" in url:
        print("POST.json: placeholder (post not live yet) — replace after posting")
    elif re.fullmatch(r"https://(www\.|mobile\.)?(x\.com|twitter\.com)/\w+/status/\d+", url):
        print(f"POST.json: live post URL {url}")
    else:
        failures.append(f"POST.json url not a valid X status URL: {url}")

    if failures:
        print("FAIL:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS: draft post satisfies the bounty text rules")
    return 0


if __name__ == "__main__":
    sys.exit(main())
