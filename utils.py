import re
import nltk
from nltk.corpus import stopwords

stop_words = set(stopwords.words('english'))
stop_words = set(stopwords.words('english'))

negation_word = {'not', 'no', 'never', 'neither', 'nor'}
stop_words = stop_words - negation_word

def clean_text(text):
    # To lower letters
    text = text.lower()

    # Removing HTLM tags
    text = re.sub(r'<.*?>', '', text)

    # Removing everything thats not letter
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Tokenization and removing stop words
    words = text.split()
    cleaned_words = [w for w in words if w not in stop_words]

    return " ".join(cleaned_words)