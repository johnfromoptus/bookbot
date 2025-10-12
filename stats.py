def get_word_count(text):
    return len(text)

def get_char_count(text):
    character_dict = {}
    for character in text:
        if character not in character_dict:
            character_dict[character] = 1
        else:
            character_dict[character] += 1
    return character_dict


