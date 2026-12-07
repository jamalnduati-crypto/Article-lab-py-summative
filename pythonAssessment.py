"""Text analysis of a news article.

Reads an article from a text file and reports:
- how many times a chosen word is used
- the most common word
- the average word length
- the number of paragraphs
- the number of sentences
"""

import re
from collections import Counter

ARTICLE_FILE = "news_article.txt"


def get_words(text):
    """Return a list of lowercase words with punctuation removed."""
    return re.findall(r"[a-z0-9']+", text.lower())


def count_specific_word(text, search_word):
    """Count how many times search_word appears in text (whole word, any case)."""
    target = search_word.strip().lower()
    if not target:
        return 0
    return get_words(text).count(target)


def identify_most_common_word(text):
    """Return the most common word in text, or None if there are no words."""
    words = get_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float, ignoring punctuation."""
    words = get_words(text)
    if not words:
        return 0
    total_letters = sum(len(word.replace("'", "")) for word in words)
    return total_letters / len(words)


def count_paragraphs(text):
    """Count paragraphs, which are blocks of text separated by empty lines."""
    blocks = [block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]
    return max(1, len(blocks))


def count_sentences(text):
    """Count sentences, which end with a period, exclamation mark or question mark."""
    parts = [part for part in re.split(r"[.!?]+", text) if part.strip()]
    return max(1, len(parts))


def read_article(file_name):
    """Read the whole article file into one string."""
    with open(file_name, "r", encoding="utf-8") as file:
        return file.read()


def main():
    try:
        article = read_article(ARTICLE_FILE)
    except FileNotFoundError:
        print(f"Could not find '{ARTICLE_FILE}'. Put it in the same folder as this script.")
        return

    search_word = input("Enter a word to count: ")

    print("\n----- ARTICLE ANALYSIS -----")
    print(f"Occurrences of '{search_word}':", count_specific_word(article, search_word))
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))


if __name__ == "__main__":
    main()