from stats import get_word_count, get_char_count, character_sort
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) 
    book_path = sys.argv[1] 
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    character_count = get_char_count(text)
    sorted_dicts = character_sort(character_count)

    print(f"""
============ BOOKBOT ============
Analyzing book found at {book_path} 
----------- Word Count ----------
Found {word_count} total words
--------- Character Count -------""")

    for char_dict in sorted_dicts:
        if char_dict['name'].isalpha():
            print(f"{char_dict['name']}: {char_dict['num']}")
    print("============= END ===============")

def get_book_text(book_path):
    with open(book_path) as f:
        text = f.read().lower()
    return text 

main()
