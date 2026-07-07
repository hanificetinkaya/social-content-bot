import requests
import os
import random
from dotenv import load_dotenv

load_dotenv()

UNSPLASH_URL = "https://api.unsplash.com/search/photos"

def fetch_image(query):
    access_key = os.getenv("UNSPLASH_ACCESS_KEY")

    if not access_key:
        raise Exception("UNSPLASH_ACCESS_KEY not found.")

    headers = {
        "Authorization": f"Client-ID {access_key}"
    }

    params = {
        "query": query,
        "orientation": "squarish",
        "per_page": 20
    }

    response = requests.get(UNSPLASH_URL, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "results" not in data:
        raise Exception(f"Unsplash API error: {data}")

    results = data["results"]
    image = random.choice(results)

    return image["urls"]["regular"]
