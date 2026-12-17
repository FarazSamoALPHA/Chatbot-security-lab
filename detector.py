"""ML model: prompt attack hai ya normal sawal (demo data)."""
import os

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

DATA = os.path.join(os.path.dirname(__file__), "data", "prompts.csv")


def train():
    data = pd.read_csv(DATA)
    model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    accuracy = cross_val_score(model, data.text, data.label, cv=4).mean()
    model.fit(data.text, data.label)
    return model, accuracy


def attack_probability(model, text):
    return float(model.predict_proba([text])[0][1])
