import os
import textwrap
import requests

from io import BytesIO
from datetime import datetime

from PIL import (
    Image,
    ImageDraw,
    ImageFont
)


OUTPUT_DIR = "output/images"

FONT_BOLD = "assets/fonts/Montserrat-Bold.ttf"
FONT_REGULAR = "assets/fonts/Montserrat-Regular.ttf"

IMAGE_SIZE = (1080, 1080)


def ensure_output_directory():
    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True
    )


def download_image(image_url: str) -> Image.Image:
    response = requests.get(
        image_url,
        timeout=30
    )

    response.raise_for_status()

    image = Image.open(
        BytesIO(response.content)
    )

    return image.convert("RGB")


def create_overlay(image: Image.Image):
    overlay = Image.new(
        "RGBA",
        image.size,
        (0, 0, 0, 110)
    )

    return Image.alpha_composite(
        image.convert("RGBA"),
        overlay
    )


def generate_image(
    word_data: dict,
    image_url: str
) -> str:

    ensure_output_directory()

    image = download_image(
        image_url
    )

    image = image.resize(
        IMAGE_SIZE
    )

    image = create_overlay(
        image
    )

    draw = ImageDraw.Draw(
        image
    )

    title_font = ImageFont.truetype(
        FONT_BOLD,
        120
    )

    translation_font = ImageFont.truetype(
        FONT_REGULAR,
        60
    )

    example_font = ImageFont.truetype(
        FONT_REGULAR,
        42
    )

    word = word_data["word"]
    translation = word_data["translation"]
    example = word_data["example"]

    title_bbox = draw.textbbox(
        (0, 0),
        word,
        font=title_font
    )

    title_width = (
        title_bbox[2] - title_bbox[0]
    )

    draw.text(
        (
            (1080 - title_width) / 2,
            300
        ),
        word,
        fill="white",
        font=title_font
    )

    translation_bbox = draw.textbbox(
        (0, 0),
        translation,
        font=translation_font
    )

    translation_width = (
        translation_bbox[2]
        - translation_bbox[0]
    )

    draw.text(
        (
            (1080 - translation_width) / 2,
            470
        ),
        translation,
        fill="white",
        font=translation_font
    )

    wrapped_example = textwrap.fill(
        example,
        width=30
    )

    example_bbox = draw.multiline_textbbox(
        (0, 0),
        wrapped_example,
        font=example_font,
        align="center"
    )

    example_width = (
        example_bbox[2]
        - example_bbox[0]
    )

    draw.multiline_text(
        (
            (1080 - example_width) / 2,
            650
        ),
        wrapped_example,
        fill="white",
        font=example_font,
        align="center",
        spacing=10
    )

    slug = (
        word.lower()
        .replace("ı", "i")
        .replace("ü", "u")
        .replace("ö", "o")
        .replace("ş", "s")
        .replace("ç", "c")
        .replace("ğ", "g")
    )

    filename = (
        f"{datetime.now():%Y-%m-%d}-{slug}.png"
    )

    output_path = os.path.join(
        OUTPUT_DIR,
        filename
    )

    image.convert("RGB").save(
        output_path,
        quality=95
    )

    return output_path