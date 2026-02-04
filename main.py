import sys
from stats import get_num_words, count_letter, sort_dict

def get_book_text(filepath):
    with open(filepath) as f:
        book = f.read()
        
    return book

def printing_format(num_words, sorted_dict):
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for this_dict in sorted_dict:
        if this_dict['char'].isalpha():
            print(f"{this_dict['char']}: {this_dict['num']}")
    print("============= END ===============")

def main():
    arguments = sys.argv

    if len(arguments) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]

    book = get_book_text(filepath)
    num_words = get_num_words(book)
    letter_count = count_letter(book)
    sorted_dict = sort_dict(letter_count)

    printing_format(num_words, sorted_dict)

main()