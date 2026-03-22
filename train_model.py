import os
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Load data
df = pd.read_csv("rejections.csv")

X = df["rejection_text"]
y = df["category"]

# Build model pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(max_iter=1000))
])

# Train
model.fit(X, y)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/rejection_model.pkl")

# Save category-to-solution lookup
solutions = df.drop_duplicates("category").set_index("category")["solution"].to_dict()
joblib.dump(solutions, "model/solutions.pkl")

print("Model trained and saved.")