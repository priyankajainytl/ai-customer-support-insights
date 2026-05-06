import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ai.classification import classify_ticket
from src.ai.sentiment import analyze_sentiment
from src.ai.summarization import summarize_text

st.set_page_config(page_title="AI Customer Support", layout="centered")

st.title("🤖 AI Customer Support System")

st.write("Analyze customer complaints using AI")

# Input
user_input = st.text_area("Enter customer complaint:")

# Button
if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter a complaint")
    else:
        with st.spinner("Analyzing..."):
            category = classify_ticket(user_input)
            sentiment = analyze_sentiment(user_input)
            summary = summarize_text(user_input)

        st.subheader("📊 Results")
        st.write(f"**Category:** {category}")
        st.write(f"**Sentiment:** {sentiment}")
        st.write(f"**Summary:** {summary}")