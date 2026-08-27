import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# ---------------------------------------------------------
# LOAD TRAINING DATA
# ---------------------------------------------------------

BASE_DIR = os.path.dirname(__file__)
DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "fake_internship_messages.csv"
)


def load_data():
    df = pd.read_csv(DATA_PATH)

    # Remove empty rows
    df = df.dropna(subset=["text", "label"])

    # Make sure labels are lowercase
    df["label"] = df["label"].str.lower().str.strip()

    return df


# ---------------------------------------------------------
# TRAIN NAIVE BAYES MODEL
# ---------------------------------------------------------

def train_model():

    df = load_data()

    X = df["text"]
    y = df["label"]

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # TF-IDF converts text into numerical features
    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )

    # Transform training text
    X_train_tfidf = vectorizer.fit_transform(X_train)

    # Transform test text
    X_test_tfidf = vectorizer.transform(X_test)

    # Naive Bayes classifier
    model = MultinomialNB()

    model.fit(X_train_tfidf, y_train)

    # Evaluate model
    predictions = model.predict(X_test_tfidf)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test,
        predictions,
        pos_label="fake",
        zero_division=0
    )
    recall = recall_score(
        y_test,
        predictions,
        pos_label="fake",
        zero_division=0
    )
    f1 = f1_score(
        y_test,
        predictions,
        pos_label="fake",
        zero_division=0
    )

    metrics = {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4)
    }

    return vectorizer, model, metrics


# ---------------------------------------------------------
# TRAIN MODEL WHEN APPLICATION STARTS
# ---------------------------------------------------------

vectorizer, model, metrics = train_model()


# ---------------------------------------------------------
# PREDICT FAKE / GENUINE INTERNSHIP
# ---------------------------------------------------------

def fake_offer_detector(text):

    if not text or not text.strip():
        return "Please provide an internship message."

    # Convert input into TF-IDF features
    text_vector = vectorizer.transform([text])

    # Predict label
    prediction = model.predict(text_vector)[0]

    # Get probability
    probabilities = model.predict_proba(text_vector)[0]

    # Find probability of predicted class
    class_probabilities = dict(
        zip(model.classes_, probabilities)
    )

    confidence = class_probabilities[prediction] * 100

    if prediction == "fake":
        return f"Likely Fake Internship — Confidence: {confidence:.1f}%"
    else:
        return f"Likely Genuine Internship — Confidence: {confidence:.1f}%"
