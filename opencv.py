import streamlit as st
import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download("vader_lexicon")
sia = SentimentIntensityAnalyzer()

st.title("🛒 Product Review Sentiment Analysis App")

uploaded_file = st.file_uploader("Upload CSV file with reviews", type=["csv"])

num_reviews = st.number_input("Number of reviews to analyze", 1, 500, 50)

def analyze_sentiment(text):
    score = sia.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

if uploaded_file:
    df = pd.read_csv(uploaded_file,encoding="latin1")

    possible_columns=["review","reviews","Reviews","Review"]
    review_column=None
    for col in df.columns:
        if col.lower() in possible_columns:
            review_column=col
            break
    if review_column is None:
        st.error("No review text column fouund in CSV")
    else:
        reviews=df[review_column].dropna().head(num_reviews)        
        pos = neg = neu = 0

        st.subheader("📊 Review Analysis")

        for i, review in enumerate(reviews, 1):
            sentiment = analyze_sentiment(review)

            if sentiment == "Positive":
                pos += 1
            elif sentiment == "Negative":
                neg += 1
            else:
                neu += 1

            st.write(f"*Review {i} → {sentiment}*")
            st.write(review)
            st.markdown("---")

        total = pos + neg + neu
        positive_percent = (pos / total) * 100

        st.subheader("📈 Summary")
        st.write(f"✅ Positive: {pos}")
        st.write(f"❌ Negative: {neg}")
        st.write(f"⚪ Neutral: {neu}")
        st.write(f"🔥 Positive Percentage: {positive_percent:.2f}%")

        if positive_percent >= 60:
            st.success("👍 Recommended to BUY")
        else:
            st.error("👎 Not Recommended to Buy")