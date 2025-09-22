import regex as re
from collections import Counter
import os


import os

def load_stopwords(path: str | None = None):
    '''
    This function loads stopwords from a specified file. If no path is provided,
    it defaults to 'stopwords.txt' in the same directory as this script.
    '''
    # If no path provided, look for stopwords.txt in the same directory as this script
    base = os.path.dirname(__file__)            # directory containing main.py
    file_path = path or os.path.join(base, 'stopwords.txt')

    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"Stopwords file not found: {file_path}")

    with open(file_path, 'r', encoding='utf-8') as f:
        return {line.strip().lower() for line in f if line.strip()}

def find_words_frequency(file_path, choice):
    '''
    This script takes the path of the text file to be processed as input
    and prints the top ten words and also prints their counts in the given text file.
    '''
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read().lower()

    # Use `regex`'s findall function
    all_words = re.findall(r'\b\p{L}+\b', text)
    word_frequency = Counter(all_words)
    stopwords = load_stopwords()
    if choice == 'y':
        for stopword in stopwords:
            if stopword in word_frequency:
                del word_frequency[stopword]
        most_common_words = word_frequency.most_common(10)

            # Print in tabular format
        print(f"{'Word':<15} {'Count':<5}")
        print("-" * 20)
        for word, count in most_common_words:
            print(f"{word:<15} {count:<5}")
    else:   
        most_common_words = word_frequency.most_common(10)
        # Print in tabular format
        print(f"{'Word':<15} {'Count':<5}")
        print("-" * 20)
        for word, count in most_common_words:
            print(f"{word:<15} {count:<5}")

def main():
    file_path = input("Enter the path of file : ")
    choice = input("Do you want word frequency excluding stopwords? (y/n): ").strip().lower()
    find_words_frequency(file_path, choice)

if __name__ == "__main__":
    main()
