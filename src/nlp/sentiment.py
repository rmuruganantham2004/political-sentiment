import os
import re

class SentimentAnalyzer:
    def __init__(self, model_name=None):
        # COMPLETELY DISABLE TRANSFORMERS TO PREVENT BUS ERRORS ON MAC/PYTHON 3.14
        self.use_transformers = False
        self.pos_words = {"love", "great", "amazing", "good", "win", "support", "success", "working", "facts", "unity", "progress"}
        self.neg_words = {"disaster", "failure", "bad", "worse", "radical", "failed", "lying", "danger", "destroying", "corrupt", "chaos"}
        print("Sentiment: Using High-Speed Keyword Engine (Stable)")

    def analyze(self, text):
        # Keyword based logic
        words = set(re.findall(r'\w+', text.lower()))
        pos_score = len(words.intersection(self.pos_words))
        neg_score = len(words.intersection(self.neg_words))
        
        if pos_score > neg_score:
            return {"sentiment": "Positive", "confidence": 0.85}
        elif neg_score > pos_score:
            return {"sentiment": "Negative", "confidence": 0.85}
        else:
            return {"sentiment": "Neutral", "confidence": 0.5}
