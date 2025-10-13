from stats import get_word_count, get_char_count, character_sort

def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    character_count = get_char_count(text)
    sorted_dicts = character_sort(character_count)
    # print(f"Found {word_count} total words")
    # print(character_count)
    print(f"""
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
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
