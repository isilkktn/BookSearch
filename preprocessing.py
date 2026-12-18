import re


def normalize_text(text):
    text = str(text)
    text = text.replace("I", "ı").replace("İ", "i")
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = " ".join(text.split())
    return text


def tokenize(text):
    return normalize_text(text).split()