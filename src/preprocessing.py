import string
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

def clean_text(message):

    if message is None:
        return []

    message = str(message)
    no_punctuation = [
        char for char in str(message)
        if char not in string.punctuation
    ]

    no_punctuation = ''.join(no_punctuation)

    cleaned_words = [
        word for word in no_punctuation.split()
        if word.lower() not in stopwords.words('english')
    ]

    return cleaned_words