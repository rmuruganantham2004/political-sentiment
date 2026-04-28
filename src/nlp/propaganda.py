import pandas as pd
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class PropagandaDetector:
    def __init__(self, model_name=None, dataset_path="data/propaganda_dataset.csv"):
        # COMPLETELY DISABLE TRANSFORMERS TO PREVENT BUS ERRORS ON MAC/PYTHON 3.14
        self.dataset_path = dataset_path
        self.ml_model = None
        self.vectorizer = None
        self.labels = []
        
        # Train ML Model (This is stable and works perfectly)
        if os.path.exists(dataset_path):
            self.train_ml_classifier()
        else:
            print("Propaganda: Dataset not found, using keywords only.")

    def train_ml_classifier(self):
        try:
            df = pd.read_csv(self.dataset_path)
            self.vectorizer = TfidfVectorizer(max_features=500)
            X = self.vectorizer.fit_transform(df['text'])
            y = df['label']
            self.ml_model = LogisticRegression(max_iter=1000)
            self.ml_model.fit(X, y)
            self.labels = list(self.ml_model.classes_)
            print(f"Propaganda: ML Model trained on {len(df)} samples (Stable Engine).")
        except Exception as e:
            print(f"Propaganda: ML training failed, falling back to keywords ({e})")

    def detect(self, text):
        # 1. Use the Stable ML Model first
        if self.ml_model:
            vec = self.vectorizer.transform([text])
            probs = self.ml_model.predict_proba(vec)[0]
            top_idx = probs.argmax()
            if probs[top_idx] > 0.3: # Lower threshold for more hits in demo
                tech = self.labels[top_idx]
                return {
                    "is_propaganda": tech != "Factual Reporting",
                    "technique": tech,
                    "confidence": float(probs[top_idx]),
                    "method": "ML (Stable)"
                }

        # 2. Keyword fallback for specific techniques
        keywords = {
            "radical": "Name Calling",
            "destroy": "Loaded Language",
            "freedom": "Slogans",
            "fear": "Emotional Appeal",
            "lied": "Misinformation",
            "corrupt": "Name Calling",
            "glourious": "Flag-waving",
            "traitor": "Name Calling"
        }
        text_lower = text.lower()
        for word, tech in keywords.items():
            if word in text_lower:
                return {"is_propaganda": True, "technique": tech, "confidence": 0.8, "method": "Keyword"}

        return {"is_propaganda": False, "technique": "None", "confidence": 1.0, "method": "Heuristic"}
