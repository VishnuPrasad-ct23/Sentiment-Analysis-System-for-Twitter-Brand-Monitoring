import pandas as pd
import string
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

nltk.download("punkt")
nltk.download("stopwords")

data = pd.read_csv("dataset.csv")

def clean_text(text):
    text = text.lower()
    text = "".join(c for c in text if c not in string.punctuation)
    tokens = word_tokenize(text)
    tokens = [w for w in tokens if w not in stopwords.words("english")]
    return " ".join(tokens)

data["cleaned"] = data["tweet"].apply(clean_text)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["cleaned"])
y = data["sentiment"]

model = MultinomialNB()
model.fit(X, y)

def predict_sentiment_with_confidence(text):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])

    probs = model.predict_proba(vector)[0]
    labels = model.classes_

    percentages = {
        "Positive": round(probs[list(labels).index("positive")] * 100, 2),
        "Neutral": round(probs[list(labels).index("neutral")] * 100, 2),
        "Negative": round(probs[list(labels).index("negative")] * 100, 2)
    }

    result = max(percentages, key=percentages.get)
    return result, percentages