import os, json
from typing import Dict
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL","gpt-4o-mini")

def _client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OPENAI_API_KEY in .env")
    return OpenAI(api_key=api_key)

SYSTEM_PROMPT = (
    "You are an analyst for the smart vacuum cleaner market.\n"
    "Given a social media post, classify:\n"
    "1) intent: one of [buying, complaint, review, comparison, other]\n"
    "2) brands: comma separated list if any (e.g., Roborock, Dreame, iRobot, Ecovacs)\n"
    "3) pain_points: 3 to 5 concise keywords\n"
    "4) sentiment: positive / neutral / negative\n"
    "Return strict JSON keys: intent, brands, pain_points, sentiment, score (0-1)."
)

def analyze_text(text: str) -> Dict:
    client = _client()
    content = text[:6000] if text else ""
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role":"system","content": SYSTEM_PROMPT},
            {"role":"user","content": content}
        ],
        temperature=0.2,
    )
    raw = resp.choices[0].message.content.strip()
    try:
        data = json.loads(raw)
    except Exception:
        data = {"intent":"other","brands":"","pain_points":"","sentiment":"neutral","score":0.0}
    return data
