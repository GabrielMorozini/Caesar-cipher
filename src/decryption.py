from src.utils import shift_text


def decrypt_text(text, key):
    return shift_text(text, -key)