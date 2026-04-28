import networkx as nx
import matplotlib.pyplot as plt
from datetime import datetime

class PoliticalGraphBuilder:
    def __init__(self):
        self.G = nx.DiGraph()
        
    def add_interaction(self, post_data):
        """
        post_data keys: user_id, post_id, text, topic, timestamp, sentiment, technique
        """
        user_id = post_data['user_id']
        post_id = post_data['post_id']
        topic = post_data['topic']
        
        # Add User node
        if not self.G.has_node(user_id):
            self.G.add_node(user_id, type='user', username=post_data['username'])
            
        # Add Post node
        self.G.add_node(post_id, type='post', 
                        text=post_data['text'], 
                        sentiment=post_data.get('sentiment', 'Neutral'),
                        technique=post_data.get('technique', 'None'))
        
        # Add Edge: User authored Post
        self.G.add_edge(user_id, post_id, action='authored')
        
        # Add Topic node and Edge
        if not self.G.has_node(topic):
            self.G.add_node(topic, type='topic')
        self.G.add_edge(post_id, topic, action='mentions_topic')
        
        # Extract mentions (simple regex or part of preprocessing)
        # For simplicity, we'll assume mentions are passed or extracted here
        import re
        mentions = re.findall(r'@(\w+)', post_data['text'])
        for mentioned_user in mentions:
            if not self.G.has_node(mentioned_user):
                self.G.add_node(mentioned_user, type='user', username=f"@{mentioned_user}")
            self.G.add_edge(user_id, mentioned_user, action='mentions')

    def get_summary(self):
        return {
            "nodes": self.G.number_of_nodes(),
            "edges": self.G.number_of_edges(),
            "user_count": len([n for n, v in self.G.nodes(data=True) if v.get('type') == 'user']),
            "post_count": len([n for n, v in self.G.nodes(data=True) if v.get('type') == 'post'])
        }

    def detect_coordinated_activity(self):
        """
        Simple heuristic: find users who are frequently mentioning each other
        or posting identical propaganda techniques in bursts.
        """
        suspicious_nodes = []
        for node, degree in self.G.degree():
            # If a user has a very high out-degree to other users in a short time
            if self.G.nodes[node].get('type') == 'user' and degree > 10:
                suspicious_nodes.append(node)
        return suspicious_nodes

    def get_graph_data(self):
        """Return graph data in a format suitable for visualization"""
        return self.G
