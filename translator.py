import json
import time

from sounds import play_beep_sound, play_bep_sound


def load_chars():
    with open("charaters.json") as f:
        chars = json.load(f)
        return chars


def text_to_morze(string: str):
    chars = load_chars()
    output = []
    string_in_list = list(string.upper())
    
    for letter in string_in_list:
        output.append(chars.get(f"{letter}"))
    return output

def print_output(data):
    result = " ".join(data)
    print(result)


def morze_to_sound(data):
    for item in data:
        symbols = list(item)
        
        for symbol in symbols:
            if symbol == ".":
                play_bep_sound()
            elif symbol == "-":
                play_beep_sound()
        time.sleep(0.3)