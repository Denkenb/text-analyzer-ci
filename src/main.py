import argparse
from collections import Counter


def analyze_text(text: str) -> tuple[int, dict[str, int]]:
    """Return the word count and frequencies in order of first appearance."""
    words = text.casefold().split()
    if not words:
        raise ValueError("введите непустой текст.")
    return len(set(words)), dict(Counter(words))


def main() -> None:
    parser = argparse.ArgumentParser(description="Подсчёт слов и их частот в тексте.")
    parser.add_argument("text", nargs="?", metavar="ТЕКСТ", help="текст в кавычках")
    args = parser.parse_args()

    if args.text is None:
        parser.exit(2, 'Как запустить: python src/main.py "Кот кот пёс"\n')

    try:
        total, frequencies = analyze_text(args.text)
    except ValueError as error:
        parser.exit(2, f"Ошибка: {error}\n")

    print(f"Всего слов: {total}")
    for word, frequency in frequencies.items():
        print(f"{word}: {frequency}")


if __name__ == "__main__":
    main()
