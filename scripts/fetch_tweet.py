#!/usr/bin/env python3
"""Zero-login, zero-ban-risk X (Twitter) post fetcher via public FxTwitter API."""

import json
import re
import sys
import urllib.error
import urllib.request

TWEET_URL_RE = re.compile(
    r"(?:https?://)?(?:www\.)?(?:x\.com|twitter\.com|fxtwitter\.com|vxtwitter\.com)/([A-Za-z0-9_]+)/status/(\d+)"
)


def fetch_tweet(url: str) -> dict:
    match = TWEET_URL_RE.search(url)
    if not match:
        return {"url": url, "error": "Invalid X/Twitter status URL"}

    user, status_id = match.group(1), match.group(2)
    api_url = f"https://api.fxtwitter.com/{user}/status/{status_id}"
    req = urllib.request.Request(
        api_url,
        headers={
            "User-Agent": "ai-product-scout/1.0 (+https://github.com)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return {"url": url, "error": str(exc)}

    tweet = data.get("tweet") or {}
    author = tweet.get("author") or {}
    media = tweet.get("media") or {}
    quote = tweet.get("quote") or {}

    result = {
        "url": tweet.get("url") or f"https://x.com/{user}/status/{status_id}",
        "author": f"{author.get('name', '')} (@{author.get('screen_name', user)})".strip(),
        "created_at": tweet.get("created_at"),
        "text": tweet.get("text"),
        "likes": tweet.get("likes"),
        "retweets": tweet.get("retweets"),
        "replies": tweet.get("replies"),
        "bookmarks": tweet.get("bookmarks"),
        "views": tweet.get("views"),
        "has_media": bool(media.get("all") or media.get("photos") or media.get("videos")),
    }
    if quote:
        result["quoted_text"] = quote.get("text")
        result["quoted_url"] = quote.get("url")
    return result


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: fetch_tweet.py <x_status_url> [more_urls...]", file=sys.stderr)
        sys.exit(1)

    outputs = [fetch_tweet(arg) for arg in sys.argv[1:]]
    print(json.dumps(outputs, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
