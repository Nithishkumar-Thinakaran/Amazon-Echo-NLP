# Amazon Echo Reviews Sentiment Analysis Using NLP

## Project Overview

This project performs sentiment analysis on Amazon Alexa customer reviews using Natural Language Processing (NLP) and Machine Learning techniques.

The system analyzes customer feedback, preprocesses review text, extracts meaningful features, and classifies reviews as Positive or Negative sentiments.

---

## Tech Stack

### Programming Language

* Python

### Machine Learning

* Scikit-Learn
* Multinomial Naive Bayes

### NLP Libraries

* NLTK
* CountVectorizer

### Data Analysis & Visualization

* Pandas
* NumPy
* Matplotlib
* Seaborn
* WordCloud

---

## Features

* Amazon Alexa Reviews Analysis
* Text Preprocessing
* Stopword Removal
* Sentiment Classification
* Word Cloud Generation
* Missing Values Analysis
* Sentiment Distribution Visualization
* Model Training and Prediction
* Model Persistence using Pickle

---

## Dataset

| Dataset                      | Purpose                            |
| ---------------------------- | ---------------------------------- |
| Amazon Alexa Reviews Dataset | Customer review sentiment analysis |

### Dataset Attributes

* rating
* date
* variation
* verified_reviews
* feedback

---

## Project Workflow

| Step | Description                            |
| ---- | -------------------------------------- |
| 1    | Load Amazon Alexa Reviews Dataset      |
| 2    | Clean and preprocess review text       |
| 3    | Remove punctuation and stopwords       |
| 4    | Perform exploratory data analysis      |
| 5    | Generate Word Cloud and visualizations |
| 6    | Convert text into numerical vectors    |
| 7    | Train Naive Bayes Classifier           |
| 8    | Evaluate model performance             |
| 9    | Predict sentiment for new reviews      |
| 10   | Save trained model and vectorizer      |

---

## Generated Outputs

* Missing Values Heatmap
* Word Cloud Visualization
* Sentiment Distribution Chart
* Trained Sentiment Model
* Saved Vectorizer
* Sentiment Predictions

---

## Run Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Execute Project

```bash
python main.py
```

---

## Sample Predictions

```text
Alexa is fantastic and works perfectly --> Positive

Worst product ever --> Negative

Sound quality is excellent --> Positive

Device stopped working after two days --> Negative
```

---

## Model Files

```text
models/
├── sentiment_model.pkl
└── vectorizer.pkl
```

---

## Future Enhancements

* TF-IDF Vectorization
* Deep Learning Based Sentiment Analysis
* Real-Time Review Analysis
* Web-Based Dashboard
* Cloud Deployment

---

## Conclusion

The project successfully applies Natural Language Processing and Machine Learning techniques to classify Amazon Alexa customer reviews. The trained model can predict customer sentiment and provide insights into user satisfaction based on review text.
