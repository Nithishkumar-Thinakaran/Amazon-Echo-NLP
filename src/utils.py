import pickle

def save_model(model, filename):
    with open(filename, "wb") as file:
        pickle.dump(model, file)

def load_model(filename):
    with open(filename, "rb") as file:
        return pickle.load(file)

def save_vectorizer(vectorizer, filename):
    with open(filename, "wb") as file:
        pickle.dump(vectorizer, file)

def load_vectorizer(filename):
    with open(filename, "rb") as file:
        return pickle.load(file)