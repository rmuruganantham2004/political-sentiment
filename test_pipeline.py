from src.pipeline.processor import PoliticalSentimentPipeline
import time

def run_test():
    print("🚀 Initializing test pipeline...")
    pipeline = PoliticalSentimentPipeline()
    
    print("\n--- Processing 5 Mock Posts ---\n")
    for i in range(5):
        print(f"Iteration {i+1}...")
        post = pipeline.process_next()
        print(f"User: {post['username']}")
        print(f"Text: {post['text'][:60]}...")
        print(f"Sentiment: {post['sentiment']} ({post['sentiment_conf']:.2f})")
        print(f"Propaganda: {post['detected_technique']} ({post['propaganda_conf']:.2f})")
        print("-" * 30)
        time.sleep(1)
        
    print("\n--- Pipeline Stats ---")
    print(pipeline.get_stats())

if __name__ == "__main__":
    run_test()
