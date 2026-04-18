import re


def count_words(sentence):
    words = re.findall(r"\b\w+\b", sentence.lower())
    word_counts = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts
