from src.word_selector import get_random_word
from src.image_fetcher import fetch_image
from src.image_generator import generate_image
from src.caption_generator import generate_caption
from src.cloudinary_uploader import upload_image
from src.instagram_publisher import publish_post


def main():
    word_data = get_random_word()

    image_query = word_data.get(
        "image_query",
        word_data["translation"]
    )

    image_url = fetch_image(
        image_query
    )

    image_path = generate_image(
        word_data,
        image_url
    )

    caption = generate_caption(
        word_data
    )

    public_image_url = upload_image(
        image_path
    )

    result = publish_post(
        public_image_url,
        caption
    )

    print(result)


if __name__ == "__main__":
    main()