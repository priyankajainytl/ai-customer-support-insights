import streamlit as st
import sys
import os

# Fix import path
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

# AI modules
from src.ai.classification import classify_ticket
from src.ai.sentiment import analyze_sentiment
from src.ai.summarization import summarize_text
from src.ai.response_generator import generate_ai_response

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Customer Support System",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# HEADER
# -----------------------------
st.title("🤖 AI-Powered Customer Support System")

st.markdown("""
Analyze customer complaints using AI and generate:

- 📂 Ticket Classification
- 😊 Sentiment Analysis
- 📝 Complaint Summary
- 🤖 AI Suggested Response
""")

st.divider()

# -----------------------------
# SAMPLE EXAMPLES
# -----------------------------
st.subheader("💡 Try Example Complaints")

example_1 = "I was charged twice for my subscription payment."
example_2 = "I cannot log into my account even after resetting my password."
example_3 = "I requested a refund two weeks ago and still have not received it."

st.code(example_1)
st.code(example_2)
st.code(example_3)

st.divider()

# -----------------------------
# USER INPUT
# -----------------------------
user_input = st.text_area(
    "📥 Enter Customer Complaint",
    height=180,
    placeholder="Type customer complaint here..."
)

# -----------------------------
# ANALYZE BUTTON
# -----------------------------
if st.button("🚀 Analyze Complaint"):

    if user_input.strip() == "":
        st.warning("Please enter a customer complaint.")

    else:

        with st.spinner("Analyzing complaint using AI..."):

            # AI Processing
            category = classify_ticket(user_input)

            sentiment = analyze_sentiment(user_input)

            summary = summarize_text(user_input)

            response = generate_ai_response(
                user_input,
                category,
                sentiment
            )

        st.success("Analysis Complete!")

        st.divider()

        # -----------------------------
        # RESULTS
        # -----------------------------
        st.subheader("📊 AI Analysis Results")

        # Category
        st.markdown(f"""
### 📂 Ticket Category
**{category}**
""")

        # Sentiment
        if sentiment == "Negative":
            st.error(f"😊 Sentiment: {sentiment}")

        elif sentiment == "Positive":
            st.success(f"😊 Sentiment: {sentiment}")

        else:
            st.info(f"😊 Sentiment: {sentiment}")

        # Summary
        st.markdown(f"""
### 📝 Complaint Summary
{summary}
""")

        # AI Response
        st.markdown(f"""
### 🤖 Suggested Customer Response
{response}
""")

        # -----------------------------
        # BUSINESS ALERTS
        # -----------------------------
        st.divider()

        st.subheader("⚠️ Business Insights")

        if sentiment == "Negative":
            st.warning(
                "High-risk customer detected. Recommend priority follow-up."
            )

        if category == "Refund":
            st.info(
                "Refund-related issues may impact customer retention."
            )

        if category == "Technical Issue":
            st.info(
                "Repeated technical issues may indicate platform usability problems."
            )

# -----------------------------
# FOOTER
# -----------------------------
st.divider()

st.caption(
    "Built with Streamlit + Ollama + Local LLMs"
)