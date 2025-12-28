from stats import count_words, count_caracter, format_dict
import sys


def get_book_text(path: str):
    with open(path) as f:
        return f.read()


def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    text = get_book_text(sys.argv[1])
    num_words = count_words(text)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    caracters = count_caracter(text)
    formated_caracters = format_dict(caracters)
    for formated_caracter in formated_caracters:
        print(f"{formated_caracter["char"]}: {formated_caracter["num"]}")
    print("============= END ===============")


main()
