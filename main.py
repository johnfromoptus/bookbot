from stats import get_word_count, get_char_count 

def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    character_count = get_char_count(text)
    print(f"Found {word_count} total words")
    print(character_count)

def get_book_text(book_path):
    with open(book_path) as f:
        text = f.read().lower()
    return text 

main()
