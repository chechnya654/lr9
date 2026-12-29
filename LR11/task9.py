import re

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

def alphabet_key(word):
    return [ALPHABET.find(ch) for ch in word]


def word_frequency(filename):
    with open(filename, encoding="utf-8") as f:
        text = f.read()

    text = text.lower()
    text = re.sub(r"<[^>]*>", " ", text)
    words = re.findall(r"[а-яё]+(?:-[а-яё]+)*", text)

    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return dict(sorted(freq.items(), key=lambda item: alphabet_key(item[0])))


def show(filename):
    freq = word_frequency(filename)
    print("Файл:", filename)
    print("Всего слов:", sum(freq.values()), "| разных слов:", len(freq))
    print("Первые 10 по алфавиту:", list(freq.items())[:10])
    top = sorted(freq.items(), key=lambda item: item[1], reverse=True)[:10]
    print("10 самых частых:", top)
    print()


show("input.txt")

show("book.txt")

