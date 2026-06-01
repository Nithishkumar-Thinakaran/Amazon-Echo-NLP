import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


def plot_missing_values(df):

    plt.figure(figsize=(10, 6))

    sns.heatmap(
        df.isnull(),
        cmap="viridis",
        cbar=True,
        yticklabels=False
    )

    plt.title("Missing Values Heatmap")
    plt.show()

    print("\nMissing Values:\n")
    print(df.isnull().sum())


def generate_wordcloud(df):

    text = " ".join(df["verified_reviews"].dropna().astype(str))

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color="white"
    ).generate(text)

    plt.figure(figsize=(15, 8))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud")
    plt.show()


def plot_sentiment_distribution(df):

    plt.figure(figsize=(8, 5))

    sns.countplot(
        x="feedback",
        data=df
    )

    plt.title("Sentiment Distribution")
    plt.xlabel("Feedback")
    plt.ylabel("Count")

    plt.show()