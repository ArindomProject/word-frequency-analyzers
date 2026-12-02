
import re
from collections import Counter

# Accept paragraph from user
text = input("Enter a paragraph: ")

# Clean extra whitespace
text = " ".join(text.split())

# Convert text to lowercase and extract words
words = re.findall(r'\b\w+\b', text.lower())

# Count frequency of each word
word_count = Counter(words)

# Display word frequencies
print("\nWord Frequencies:")
for word, count in word_count.items():
    print(f"{word}: {count}")

# Display top three frequent words
print("\nTop 3 Most Frequent Words:")
for word, count in word_count.most_common(3):
    print(f"{word}: {count}")
