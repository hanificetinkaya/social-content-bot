import os
import requests

from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv(
    "INSTAGRAM_ACCESS_TOKEN"
)

USER_ID = os.getenv(
    "INSTAGRAM_USER_ID"
)

BASE_URL = "https://graph.facebook.com/v25.0"


def publish_post(
    image_url: str,
    caption: str
):
    create_container_url = (
        f"{BASE_URL}/{USER_ID}/media"
    )

    create_payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": ACCESS_TOKEN
    }

    response = requests.post(
        create_container_url,
        data=create_payload
    )

    print(response.status_code)
    print(response.text)

    response.raise_for_status()

    creation_id = (
        response.json()["id"]
    )

    publish_url = (
        f"{BASE_URL}/{USER_ID}/media_publish"
    )

    publish_payload = {
        "creation_id": creation_id,
        "access_token": ACCESS_TOKEN
    }

    response = requests.post(
        publish_url,
        data=publish_payload
    )

    response.raise_for_status()

    return response.json()