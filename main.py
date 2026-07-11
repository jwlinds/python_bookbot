
from stats import get_num_words, get_char_counts, chars_dict_to_sorted_list
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def print_report(book_path, num_words, sorted_char_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------") 
    for pair in sorted_char_list:
        if not pair[0].isalpha():
            continue
        print(f"{pair[0]}: {pair[1]}")
    print("============== END =-============")

def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 main.py <path_to_book>")
    else:
        book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    char_counts = get_char_counts(book_text)
    sorted_char_list = chars_dict_to_sorted_list(char_counts)
    print_report(book_path, num_words, sorted_char_list)

main()
