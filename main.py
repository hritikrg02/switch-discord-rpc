# file:     main.py
# author:   Hritik "Ricky" Saynganthone | hritik@saynganth.one

from dotenv import load_dotenv
from pypresence import Presence
from bs4 import BeautifulSoup
from pypresence import Presence

import os
import time
import sys
import requests

load_dotenv(".env.local")

APP_ID = os.getenv("APP_ID")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"
    )
}  # fake user agent


def search_deku(query: str):
    resp = requests.get(
        "https://searching.nintendo-europe.com/en/select",
        params={"q": query, "fq": "type:GAME", "rows": 1, "wt": "json"},
        timeout=10,
    )
    resp.raise_for_status()

    docs = resp.json()["response"]["docs"]
    if not docs:
        sys.exit(f"no game found for: {query}")

    game = docs[0]
    image_url = game["image_url_sq_s"]
    if image_url.startswith("//"):
        image_url = "https:" + image_url

    return game["title"], image_url, "https://www.nintendo.com" + game["url"]


def main():
    query = " ".join(sys.argv[1:])
    result = search_deku(query)

    title, image_url, item_url = result
    print(f"found: {title}")
    print(f"image: {image_url}")
    print(f"page:  {item_url}")

    rpc = Presence(APP_ID)
    rpc.connect()

    rpc.update(
        state=title,
        state_url=item_url,
        large_image=image_url,
        large_text=title,
        start=time.time(),
    )

    print("rpc set")

    try:
        while True:
            time.sleep(15)

    except KeyboardInterrupt:
        rpc.clear()
        rpc.close()


if __name__ == "__main__":
    main()
