# Political Sentiment & Propaganda Detection System

An intelligent, real-time system that analyzes political content using Natural Language Processing (NLP) and Graph Machine Learning.

## 🚀 Features
- **Real-Time Sentiment Analysis**: Uses RoBERTa fine-tuned on social media data to classify content polarity.
- **Propaganda Detection**: Zero-shot classification (BART) to detect techniques like emotional appeal, misinformation, and bias.
- **Graph Influence Modeling**: NetworkX-based graph construction to track user-post relationships and information flow.
- **Interactive Dashboard**: Streamlit-based UI for live monitoring of trends and network patterns.

## 📁 Project Structure
- `app/`: Streamlit dashboard code.
- `src/ingestion/`: Data simulation and API clients.
- `src/nlp/`: Sentiment and Propaganda detection modules.
- `src/graph/`: Graph construction and analysis logic.
- `src/pipeline/`: Orchestration layer.

## 🛠️ Setup & Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Dashboard**:
   ```bash
   streamlit run app/main.py
   ```

3. **Run Pipeline Tests**:
   ```bash
   python3 test_pipeline.py
   ```

## 🔌 Connecting Real APIs
To move beyond simulation, update `src/ingestion/api_client.py` (to be implemented) with your credentials for:
- **X (Twitter) API**: For real-time tweets.
- **Reddit API (PRAW)**: For community discussions.
- **NewsAPI**: For mainstream media coverage.

## 🧠 Future Scope
- Integration with Graph Neural Networks (PyTorch Geometric) for automated bot detection.
- Multi-language support for international political monitoring.
- Real-time alerts via Webhooks/Telegram.
