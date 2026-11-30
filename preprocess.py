import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Required NLTK data download (only downloads if not already present)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    # 1. Lowercase
    text = text.lower()

    # 2. Remove URLs and email addresses
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)
    text = re.sub(r"\S+@\S+", "", text)

    # 3. Keep only alphabets (remove numbers & punctuation)
    text = re.sub(r"[^a-z\s]", " ", text)

    # 4. Tokenize, remove stopwords, and lemmatize
    words = text.split()
    cleaned_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words and len(word) > 1
    ]

    return " ".join(cleaned_words)


# Quick test block
if __name__ == "__main__":
    sample = "URGENT!! Meeting scheduled at https://meet.google.com/abc-xyz regarding Invoice #4521. Please reply ASAP!"
    print("Original:", sample)
    print("Cleaned :", clean_text(sample))