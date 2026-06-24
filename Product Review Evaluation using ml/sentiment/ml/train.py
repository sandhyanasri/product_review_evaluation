import pandas as pd
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import VotingClassifier
from .preprocess import clean_text

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(BASE_DIR, "datasets", "reviews.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "models.pkl")

# Load dataset
df = pd.read_csv(DATASET_PATH)

df["clean"] = df["review"].apply(clean_text)

X = df["clean"]
y = df["sentiment"]

vectorizer = TfidfVectorizer(max_features=5000)
X_vec = vectorizer.fit_transform(X)

model = VotingClassifier(
    estimators=[
        ("nb", MultinomialNB()),
        ("lr", LogisticRegression(max_iter=1000)),
        ("svm", SVC(probability=True)),
    ],
    voting="soft"
)

model.fit(X_vec, y)

# Save model
joblib.dump((vectorizer, model), MODEL_PATH)

print("✅ ML model trained and saved as models.pkl")
