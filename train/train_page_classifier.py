import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "MECHANICAL FLOOR PLAN M2.01",
    "MECHANICAL PLAN HVAC",
    "AIR HANDLING UNIT SCHEDULE",
    "LOUVER SCHEDULE",
    "ARCHITECTURAL REFLECTED CEILING PLAN",
    "ELECTRICAL LEGEND"
]

labels = [0, 0, 1, 1, 2, 2]

vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(texts)

model = LogisticRegression(max_iter=1000)
model.fit(X, labels)

joblib.dump((model, vectorizer), "models/page_classifier.pkl")
print("✅ Page classifier trained")
