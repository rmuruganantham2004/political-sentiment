import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
torch.set_num_threads(1) # Limit threading to avoid bus errors on Mac

from src.pipeline.processor import PoliticalSentimentPipeline
import time
from datetime import datetime

# Page config
st.set_page_config(page_title="Political Intelligence Dashboard", layout="wide", page_icon="🗳️")

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #3e4451;
    }
    h1, h2, h3 {
        color: #ffffff;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session State
if 'run_simulation' not in st.session_state:
    st.session_state.run_simulation = False

# Sidebar
st.sidebar.title("🛠️ Control Panel")
start_analysis = st.sidebar.button("🚀 Start Real-Time Analysis")
stop_analysis = st.sidebar.button("🛑 Stop Analysis")

if stop_analysis:
    st.session_state.run_simulation = False

if start_analysis:
    if 'pipeline' not in st.session_state:
        with st.spinner("Initializing Intelligent Pipeline (Loading Transformers)..."):
            try:
                # Force cleanup of any previous instances
                if 'pipeline' in st.session_state:
                    del st.session_state.pipeline
                st.session_state.pipeline = PoliticalSentimentPipeline()
            except Exception as e:
                st.error(f"Initialization Error: {e}")
                st.stop()
    st.session_state.run_simulation = True

st.sidebar.markdown("---")
st.sidebar.subheader("🧠 Model Intelligence")
st.sidebar.info("""
- **Sentiment**: RoBERTa
- **Propaganda**: Hybrid (ML + Zero-Shot)
- **Graph**: NetworkX / GNN-ready
""")


# Show dataset info if available
if os.path.exists("data/propaganda_dataset.csv"):
    df_train = pd.read_csv("data/propaganda_dataset.csv")
    st.sidebar.success(f"📈 Propaganda model trained on {len(df_train)} samples.")


# Main Dashboard
st.title("🗳️ Political Sentiment & Propaganda Intelligence")
st.markdown("---")

# Layout
col1, col2, col3, col4 = st.columns(4)
metric_total = col1.empty()
metric_prop = col2.empty()
metric_sentiment = col3.empty()
metric_graph = col4.empty()

# Charts row
c1, c2 = st.columns([2, 1])
sentiment_chart = c1.empty()
topic_chart = c2.empty()

# Live Feed and Graph row
st.markdown("### 📡 Live Intelligence Feed")
feed_table = st.empty()

# Simulation Loop
if st.session_state.run_simulation:
    while st.session_state.run_simulation:
        # Process 1-2 posts per iteration
        import random
        for _ in range(random.randint(1, 2)):
            st.session_state.pipeline.process_next()
        
        stats = st.session_state.pipeline.get_stats()
        df = st.session_state.pipeline.get_recent_df()
        
        # Update Metrics
        metric_total.metric("Total Posts", stats['total_processed'])
        metric_prop.metric("Propaganda Hits", stats['propaganda_count'], delta=f"{stats['propaganda_count']} detected", delta_color="inverse")
        
        pos_count = stats['sentiment_counts'].get('Positive', 0)
        neg_count = stats['sentiment_counts'].get('Negative', 0)
        metric_sentiment.metric("Sentiment Polarity", f"{pos_count - neg_count}", delta="Polarity Score")
        
        metric_graph.metric("Graph Nodes", stats['graph_summary']['nodes'])
        
        # Update Sentiment Chart
        if not df.empty:
            df['timestamp_dt'] = pd.to_datetime(df['timestamp'])
            sentiment_ts = df.groupby(['timestamp_dt', 'sentiment']).size().reset_index(name='count')
            fig_sent = px.line(sentiment_ts, x='timestamp_dt', y='count', color='sentiment', 
                              title="Sentiment Trends Over Time",
                              color_discrete_map={"Positive": "#00CC96", "Negative": "#EF553B", "Neutral": "#636EFA"},
                              template="plotly_dark")
            sentiment_chart.plotly_chart(fig_sent, use_container_width=True)
            
            # Topic Chart
            fig_topic = px.pie(values=list(stats['top_topics'].values()), names=list(stats['top_topics'].keys()), 
                              title="Active Political Topics", hole=0.4, template="plotly_dark")
            topic_chart.plotly_chart(fig_topic, use_container_width=True)
            
            # Feed Table
            display_df = df[['timestamp', 'username', 'text', 'sentiment', 'detected_technique', 'is_propaganda', 'method']].tail(10).iloc[::-1]
            feed_table.table(display_df)
            
        time.sleep(1)
else:
    st.info("Click 'Start Real-Time Analysis' in the sidebar to begin processing the stream.")
    
    # Show static stats if they exist
    if 'pipeline' in st.session_state:
        stats = st.session_state.pipeline.get_stats()
        if stats:
            st.success(f"Pipeline ready. {stats['total_processed']} items in buffer.")
