import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import time

class PoliticalDataSimulator:
    def __init__(self):
        self.topics = ["Election 2024", "Economy", "Climate Policy", "Healthcare Reform", "Foreign Relations"]
        self.users = [f"user_{i}" for i in range(1, 51)]
        self.templates = [
            "I can't believe the new {topic} proposal. This is exactly what we need! #politics",
            "The {topic} situation is getting worse. We need immediate change.",
            "Why is nobody talking about the impact of {topic} on middle class families?",
            "Support for {topic} is surging in the latest polls. A big win for the party.",
            "The mainstream media is lying to you about {topic}. Do your own research!",
            "New data shows {topic} policies are actually working. Facts over feelings.",
            "This is a total disaster. The administration has failed on {topic}.",
            "Proud to stand with our leaders on the {topic} issue. Strength and unity!",
            "The opposition's stance on {topic} is dangerously radical.",
            "Just read a great article on {topic}. Highly recommend checking it out."
        ]
        
    def generate_post(self):
        user = random.choice(self.users)
        topic = random.choice(self.topics)
        text = random.choice(self.templates).format(topic=topic)
        
        # Simulate some propaganda indicators
        has_propaganda = random.random() < 0.2
        if has_propaganda:
            propaganda_types = ["Emotional Appeal", "Misinformation", "Name Calling", "Slogans"]
            technique = random.choice(propaganda_types)
        else:
            technique = "None"
            
        post = {
            "post_id": f"p_{random.getrandbits(32)}",
            "user_id": user,
            "username": f"@{user}",
            "text": text,
            "timestamp": datetime.now().isoformat(),
            "likes": random.randint(0, 1000),
            "retweets": random.randint(0, 500),
            "replies": random.randint(0, 200),
            "topic": topic,
            "technique": technique # Ground truth for testing
        }
        return post

    def stream_data(self, interval=2):
        """Simulate a real-time stream of data"""
        while True:
            yield self.generate_post()
            time.sleep(interval)

if __name__ == "__main__":
    simulator = PoliticalDataSimulator()
    print("Starting data stream simulation...")
    for post in simulator.stream_data(interval=1):
        print(f"[{post['timestamp']}] {post['username']}: {post['text'][:50]}...")
        if post['technique'] != "None":
            print(f"   >>> Propaganda Detected: {post['technique']}")
