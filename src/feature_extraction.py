from sklearn.feature_extraction.text import CountVectorizer
from src.preprocessing import clean_text


def create_vectorizer():
    return CountVectorizer(
        analyzer=clean_text
    )