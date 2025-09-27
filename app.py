import streamlit as st
from textblob import TextBlob
import nltk

# Download necessary NLTK data
nltk.download('punkt')

# Streamlit app
st.set_page_config(page_title="Twitter Sentiment Analysis", page_icon="🐦", layout="centered")
st.title("🐦 Twitter Sentiment Analysis Tool")
st.write("Enter a tweet or text below to analyze its sentiment:")

# Input from user
user_input = st.text_area("Enter Tweet or Text Here", height=150)

def analyze_sentiment(text):
    """Analyze sentiment using TextBlob"""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        return "Negative 😞"
    else:
        return "Neutral 😐"

if st.button("Analyze Sentiment"):
    if user_input.strip() == "":
        st.error("Please enter some text to analyze!")
    else:
        sentiment = analyze_sentiment(user_input)
        st.success(f"Sentiment: {sentiment}")
