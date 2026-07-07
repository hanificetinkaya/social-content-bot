import json

def load_hashtags(
    file_path="data/hashtags.json"
):
    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def generate_caption(
    word_data: dict
) -> str:

    hashtags_data = load_hashtags()

    hashtags = hashtags_data.get(
        "default",
        []
    )

    word = word_data["word"]
    translation = word_data["translation"]
    example = word_data["example"]

    caption = f"""
📚 Hergün Türkçe Kelime

Türkçe: {word}
İngilizce: {translation}

📝 Örnek:
{example}

{' '.join(hashtags)}
""".strip()

    return caption