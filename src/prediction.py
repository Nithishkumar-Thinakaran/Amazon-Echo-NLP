def predict_review(model, vectorizer, review):

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)

    if prediction[0] == 1:
        return "Positive"
    else:
        return "Negative"