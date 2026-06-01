from src.data_loader import load_data
from src.feature_extraction import create_vectorizer
from src.model_training import train_model
from src.prediction import predict_review
from src.visualization import (
    plot_missing_values,
    generate_wordcloud,
    plot_sentiment_distribution
)
from src.utils import save_model, save_vectorizer


# Load dataset
df = load_data("data/amazon_alexa.tsv")

print("Dataset Shape:", df.shape)
print(df.head())

# Visualizations
plot_missing_values(df)
generate_wordcloud(df)
plot_sentiment_distribution(df)

# Features and Labels
df = df.dropna(subset=["verified_reviews"])

X_text = df["verified_reviews"].astype(str)
y = df["feedback"]

# Count Vectorization
vectorizer = create_vectorizer()
X = vectorizer.fit_transform(X_text)

# Train Model
model, X_test, y_test = train_model(X, y)

# Save Model
save_model(model, "models/sentiment_model.pkl")
save_vectorizer(vectorizer, "models/vectorizer.pkl")

print("Model saved successfully.")

# Test Prediction
review = "Alexa is fantastic and works perfectly"

reviews = [
    "Alexa is fantastic and works perfectly",
    "Worst product ever",
    "Sound quality is excellent",
    "Device stopped working after two days"
]

for review in reviews:

    result = predict_review(
        model,
        vectorizer,
        review
    )

    print(f"{review} --> {result}")