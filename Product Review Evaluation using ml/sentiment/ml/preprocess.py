import re
from textblob import TextBlob

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

def get_polarity(text):
    return TextBlob(text).sentiment.polarity
