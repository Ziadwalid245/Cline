import os
import requests
from dotenv import load_dotenv

load_dotenv()
PREXELS_URL = "https://api.pexels.com/v1/search"
API_KEY = os.environ.get("PREXELS_API_KEY")


def fetch_images(words, image_per_word=1, orientation=None):
    headers = {"Authorization": API_KEY}
    results = {}
    for word in words:
        params = {"query": word, "per_page": image_per_word}
        try:
            resp = requests.get(url=PREXELS_URL, params=params, headers=headers)
            resp.raise_for_status()
            photos = resp.json().get("photos", [])
        except requests.RequestException as e:
            print(f"  ! request failed for '{word}': {e}")
            results[word] = []
            continue
        results[word] = [
            {
                "url": p["src"]["large"],
                "photographer": p["photographer"],
                "page": p["url"],
                "id": p["id"],
            }
            for p in photos
        ]
    return results


if __name__ == "__main__":
    fetch_images(words=[])
