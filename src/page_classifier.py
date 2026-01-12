import joblib
from src.config import PLAN_LABEL, SCHEDULE_LABEL, OTHER_LABEL, MODEL_PATH


class PageClassifier:
    def __init__(self):
        self.model, self.vectorizer = joblib.load(MODEL_PATH)

    def predict(self, text: str) -> int:
        X = self.vectorizer.transform([text])
        return int(self.model.predict(X)[0])

    def is_plan(self, text: str) -> bool:
        return self.predict(text) == PLAN_LABEL

    def is_schedule(self, text: str) -> bool:
        return self.predict(text) == SCHEDULE_LABEL
