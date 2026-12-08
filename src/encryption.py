import unicodedata

def remove_accentuation(word):
    decompost = unicodedata.normalize("NFD", word)
    return "".join(c for c in decompost if not unicodedata.combining(c))


def cripto(word):
    word_encrypted = ""
    for character in remove_accentuation(word):
        letter = ord(character)
        if 97 <= letter <= 122:
            letter = ((letter - 97 + 7) % 26) + 97
        elif 65 <= letter <= 90:
            letter = ((letter - 65 + 7) % 26) + 65
        word_encrypted += chr(letter)
    return word_encrypted

word = input("Digite uma palavra: ")
print(cripto(word))