file = input("Enter the file route: ")
try:
    with open(file, 'r', encoding='utf-8') as f:
        text = f.read()
except FileNotFoundError:
    print(f"File not found: {file}")
    exit(1)

#Separate the content in words
import re
words = re.findall(r'\w+', text.lower())
words_total = len(words)
print(f"Total words: {words_total}") 

from collections import Counter
word_count = Counter(words)
most_common = word_count.most_common(10)
print(f"Most common words: {most_common}")
for word, frequency in most_common:
    print(f"{word}: {frequency}")
    