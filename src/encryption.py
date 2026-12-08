from src.utils import remove_accentuation, shift_text


def encrypt_text(text, key):
    return shift_text(remove_accentuation(text), key)