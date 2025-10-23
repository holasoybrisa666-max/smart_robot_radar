import os, datetime as dt
import praw
from dotenv import load_dotenv# services/reddit_api.py
import os, time, datetime as dt
import requests
from dotenv import load_dotenv

load_dotenv()

USER_AGENT = os.getenv("REDDIT_USER_AGENT", "smart_robot_radar/0.1")
DEFAULT_KEYWORDS = [k.strip() for k in os.getenv(
    "KEYWORDS",
    "dishwasher,Bosch,Miele,KitchenAid,Whirlpool,GE,LG,Samsung,Frigidaire,Maytag,not draining,leaking,quiet dishwasher,third rack"
).split(",") if k.strip()]

DEFAULT_SUBS = [s.strip() for s in os.getenv(
    "SUBREDDITS",
    "appliances,appliancerepair,HomeImprovement,BuyItForLife,Homeowners,Frugal"
).split(",") if s.strip()]

FETCH_LIMIT = int(os.getenv("FETCH_LIMIT", "100"))
TIME_FILTER = os.getenv("TIME_FILTER", "month")  # hour/day/week/month/year/all

HTTP_PROXY  = os.getenv("HTTP_PROXY")
HTTPS_PROXY = os.getenv("HTTPS_PROXY")
PROXIES = {}
if HTTP_PROXY:  PROXIES["http"]  = HTTP_PROXY
if HTTPS_PROXY: PROXIES["https"] = HTTPS_PROXY

def _search_subreddit_json(sub: str, kw: str):
    url = f"https://www.reddit.com/r/{sub}/search.json"
    params = {"q": kw, "restrict_sr": "on", "sort": "new",
              "t": TIME_FILTER, "limit": min(FETCH_LIMIT, 100)}
    headers = {"User-Agent": USER_AGENT}
    r = requests.get(url, params=params, headers=headers,
                     proxies=PROXIES, timeout=15)
    if r.status_code != 200:
        print(f"SEARCH ERROR [{sub}] {kw} → {r.status_code}")
        return []
    try:
        return r.json().get("data", {}).get("children", [])
    except Exception as e:
        print("JSON parse error:", e)
        return []

def search_posts():
    print("DEBUG SUBS=", DEFAULT_SUBS, "KEYWORDS=", DEFAULT_KEYWORDS,
          "LIMIT=", FETCH_LIMIT, "TIME=", TIME_FILTER)
    for sub in DEFAULT_SUBS:
        for kw in DEFAULT_KEYWORDS:
            print(f"[{sub}] search: {kw}")
            items = _search_subreddit_json(sub, kw)
            for child in items:
                d = child.get("data", {})
                yield {
                    "platform": "reddit",
                    "external_id": d.get("id"),
                    "author": d.get("author") or "unknown",
                    "title": d.get("title") or "",
                    "content": (d.get("selftext") or "")[:8000],
                    "url": f"https://reddit.com{d.get('permalink','')}",
                    "created_utc": dt.datetime.utcfromtimestamp(
                        d.get("created_utc", dt.datetime.utcnow().timestamp())),
                }
            time.sleep(1.0)  # 友好限速，避免429

