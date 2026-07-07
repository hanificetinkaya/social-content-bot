import json
import random


def load_words(file_path="../data/words.json"):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_random_word(file_path="data/words.json"):
    words = load_words(file_path)

    if not words:
        raise Exception("words.json is empty.")

    return random.choice(words)