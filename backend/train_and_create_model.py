"""
Train a simple TF-IDF + LogisticRegression classifier on tiny synthetic data.
Produces model at ./model/model.pkl
"""
import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

MODEL_DIR = "model"
os.makedirs(MODEL_DIR, exist_ok=True)

# Very small synthetic dataset for demo purposes.
data = [
    ("Approve vendor invoice of $5,000 for supplies", "Finance"),
    ("Employee requests leave for maternity", "HR"),
    ("Customer reports outage on server 7", "IT"),
    ("Request to onboard new contractor in payroll", "HR"),
    ("Monthly financial report for Q3", "Finance"),
    ("Server CPU usage alert and incident", "IT"),
    ("Purchase order approval needed for laptops", "Finance"),
    ("New hire paperwork and benefits enrollment", "HR"),
    ("Database replication failed on node A", "IT"),
    ("Urgent: security patch deployment", "IT"),
]

df = pd.DataFrame(data, columns=["text","label"])

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1,2))),
    ("clf", LogisticRegression(max_iter=1000))
])

pipeline.fit(df["text"], df["label"])

joblib.dump(pipeline, os.path.join(MODEL_DIR, "model.pkl"))
print("Model trained and saved to model/model.pkl")
