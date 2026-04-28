from src.ingestion.simulator import PoliticalDataSimulator
from src.nlp.sentiment import SentimentAnalyzer
from src.nlp.propaganda import PropagandaDetector
from src.graph.builder import PoliticalGraphBuilder
import pandas as pd
from collections import deque

class PoliticalSentimentPipeline:
    def __init__(self):
        print("Initializing NLP Models... (This may take a moment)")
        self.simulator = PoliticalDataSimulator()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.propaganda_detector = PropagandaDetector()
        self.graph_builder = PoliticalGraphBuilder()
        
        self.processed_data = deque(maxlen=1000) # Keep last 1000 posts in memory
        
    def process_next(self):
        # 1. Get raw data from stream/simulator
        raw_post = self.simulator.generate_post()
        
        # 2. Analyze Sentiment
        sentiment_res = self.sentiment_analyzer.analyze(raw_post['text'])
        raw_post['sentiment'] = sentiment_res['sentiment']
        raw_post['sentiment_conf'] = sentiment_res['confidence']
        
        # 3. Detect Propaganda
        propaganda_res = self.propaganda_detector.detect(raw_post['text'])
        raw_post['detected_technique'] = propaganda_res['technique']
        raw_post['is_propaganda'] = propaganda_res['is_propaganda']
        raw_post['propaganda_conf'] = propaganda_res['confidence']
        raw_post['method'] = propaganda_res.get('method', 'N/A')
        
        # 4. Update Graph
        self.graph_builder.add_interaction(raw_post)
        
        # 5. Store processed data
        self.processed_data.append(raw_post)
        
        return raw_post

    def get_recent_df(self):
        return pd.DataFrame(list(self.processed_data))

    def get_stats(self):
        df = self.get_recent_df()
        if df.empty:
            return {}
            
        stats = {
            "total_processed": len(self.processed_data),
            "sentiment_counts": df['sentiment'].value_counts().to_dict(),
            "propaganda_count": df['is_propaganda'].sum(),
            "top_topics": df['topic'].value_counts().head(5).to_dict(),
            "graph_summary": self.graph_builder.get_summary()
        }
        return stats
