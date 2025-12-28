from collections import defaultdict
from typing import Any


def count_words(text: str) -> int:
    return len(text.split())


def count_caracter(text: str) -> dict[str, int]:
    text = text.lower()
    caracters_count = defaultdict(int)
    for caracter in text:
        caracters_count[caracter] += 1
    return caracters_count


def format_dict(caracters_count: dict) -> list[dict[str, Any]]:
    new_dict = [
        {"char": key, "num": value}
        for key, value in caracters_count.items()
        if key.isalpha()
    ]
    new_dict.sort(reverse=True, key=lambda x: x["num"])
    return new_dict
