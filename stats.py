def get_word_count(text):
    return len(text.split())

def get_char_count(text):
    character_dict = {}
    for character in text:
        if character not in character_dict:
            character_dict[character] = 1
        else:
            character_dict[character] += 1
    return character_dict

def character_sort(character_dict):
    sorted_dicts = []
    for k, v in character_dict.items():
        new_dict = {"name": k, "num": v}
        sorted_dicts.append(new_dict)
    return sorted_dicts
