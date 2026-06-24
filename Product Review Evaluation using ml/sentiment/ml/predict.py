import joblib
import os
from django.conf import settings
from .preprocess import clean_text

_vectorizer = None
_model = None

def load_model():
    global _vectorizer, _model
    if _model is None or _vectorizer is None:
        model_path = settings.ML_MODEL_PATH
        _vectorizer, _model = joblib.load(model_path)

def predict_sentiment(text):
    load_model()
    text = clean_text(text)
    vec = _vectorizer.transform([text])
    return _model.predict(vec)[0]
