import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from collections import Counter

# Download required resources (run once)
nltk.download('punkt')
nltk.download('stopwords')

# Sample Text
text = """
Artificial Intelligence is transforming the world.
Artificial Intelligence helps machines learn from data.
"""

# Tokenization
tokens = word_tokenize(text)
print("Tokens:")
print(tokens)

# Convert to lowercase
tokens = [word.lower() for word in tokens if word.isalpha()]

# Remove Stopwords
stop_words = set(stopwords.words('english'))
filtered_words = [word for word in tokens if word not in stop_words]

print("\nAfter Stopword Removal:")
print(filtered_words)

# Stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_words]

print("\nStemmed Words:")
print(stemmed_words)

# Word Frequency
word_freq = Counter(stemmed_words)

print("\nWord Frequency:")
print(word_freq)