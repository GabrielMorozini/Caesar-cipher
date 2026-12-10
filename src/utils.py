import unicodedata


def remove_accentuation(text):
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def shift_text(text, shift):
    result = ""
    for character in text:
        code = ord(character)
        if 97 <= code <= 122:
            code = (code - 97 + shift) % 26 + 97
        elif 65 <= code <= 90:
            code = (code - 65 + shift) % 26 + 65
        result += chr(code)
    return result