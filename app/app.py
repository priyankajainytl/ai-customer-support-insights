import streamlit as st
import sys
import os

# ---------------------------------------------------
# FIX IMPORT PATH
# ---------------------------------------------------
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

# ---------------------------------------------------
# IMPORT AI MODULES
# ---------------------------------------------------
from src.ai.classification import classify_ticket
from src.ai.sentiment import analyze_sentiment
from src.ai.summarization import summarize_text
from src.ai.response_generator import generate_ai_response

# ---------------------------------------------------
# IMPORT INSTRUCTIONAL LAYER
# ---------------------------------------------------
from src.instructional.modules import get_learning_module

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="AI Customer Support System",
    page_icon="🤖",
    layout="centered"
)

# ---------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------
st.markdown("""
<style>
.big-title {
    font-size: 40px;
    font-weight: bold;
    color: #4A90E2;
}

.section-title {
    font-size: 24px;
    font-weight: bold;
    margin-top: 20px;
}

.result-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #f5f5f5;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.markdown(
    '<p class="big-title">🤖 AI-Powered Customer Support System</p>',
    unsafe_allow_html=True
)

st.write("""
Analyze customer complaints using AI and generate:

- 📂 Ticket Classification
- 😊 Sentiment Analysis
- 📝 Complaint Summary
- 🤖 AI Suggested Response
- 🎓 Instructional Learning Guide
""")

st.divider()

# ---------------------------------------------------
# SAMPLE COMPLAINTS
# ---------------------------------------------------
st.subheader("💡 Example Complaints")

examples = [
    "I was charged twice for my subscription payment.",
    "I cannot log into my account after resetting my password.",
    "My refund has not been processed after 2 weeks.",
    "The mobile app crashes every time I open it.",
    "Customer support has not responded to my issue."
]

for example in examples:
    st.code(example)

st.divider()

# ---------------------------------------------------
# USER INPUT
# ---------------------------------------------------
user_input = st.text_area(
    "📥 Enter Customer Complaint",
    height=180,
    placeholder="Type customer complaint here..."
)

# ---------------------------------------------------
# ANALYZE BUTTON
# ---------------------------------------------------
if st.button("🚀 Analyze Complaint"):

    if user_input.strip() == "":
        st.warning("Please enter a customer complaint.")

    else:

        # ---------------------------------------------------
        # LOADING SPINNER
        # ---------------------------------------------------
        with st.spinner("🔄 AI is analyzing complaint..."):

            # AI Processing
            category = classify_ticket(user_input)

            sentiment = analyze_sentiment(user_input)

            summary = summarize_text(user_input)

            response = generate_ai_response(
                user_input,
                category,
                sentiment
            )

            learning_module = get_learning_module(category)

        # ---------------------------------------------------
        # SUCCESS MESSAGE
        # ---------------------------------------------------
        st.success("✅ Analysis Complete")

        st.divider()

        # ---------------------------------------------------
        # RESULTS SECTION
        # ---------------------------------------------------
        st.markdown(
            '<p class="section-title">📊 AI Analysis Results</p>',
            unsafe_allow_html=True
        )

        # ---------------- CATEGORY ----------------
        st.markdown(f"""
<div class="result-box">
<h4>📂 Ticket Category</h4>
<p>{category}</p>
</div>
""", unsafe_allow_html=True)

        # ---------------- SENTIMENT ----------------
        if sentiment == "Negative":
            st.error(f"😊 Sentiment: {sentiment}")

        elif sentiment == "Positive":
            st.success(f"😊 Sentiment: {sentiment}")

        else:
            st.info(f"😊 Sentiment: {sentiment}")

        # ---------------- SUMMARY ----------------
        st.markdown(f"""
<div class="result-box">
<h4>📝 Complaint Summary</h4>
<p>{summary}</p>
</div>
""", unsafe_allow_html=True)

        # ---------------- RESPONSE GENERATOR ----------------
        st.markdown(f"""
<div class="result-box">
<h4>🤖 Suggested Customer Response</h4>
<p>{response}</p>
</div>
""", unsafe_allow_html=True)

        # ---------------------------------------------------
        # INSTRUCTIONAL LEARNING MODULE
        # ---------------------------------------------------
        st.divider()

        st.markdown(
            '<p class="section-title">🎓 Recommended Learning Guide</p>',
            unsafe_allow_html=True
        )

        st.markdown(f"""
<div class="result-box">
<h4>{learning_module['title']}</h4>
<p><strong>Objective:</strong> {learning_module['objective']}</p>
</div>
""", unsafe_allow_html=True)

        st.markdown("### 📋 Steps to Resolve")

        for step in learning_module["steps"]:
            st.write(f"✅ {step}")

        # ---------------------------------------------------
        # BUSINESS INSIGHTS
        # ---------------------------------------------------
        st.divider()

        st.markdown(
            '<p class="section-title">⚠️ Business Insights</p>',
            unsafe_allow_html=True
        )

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

        if category == "Billing":
            st.info(
                "Billing complaints may indicate payment system issues."
            )

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
with st.sidebar:

    st.header("📌 Project Overview")

    st.write("""
This AI-powered system helps organizations:

- Analyze customer complaints
- Detect sentiment
- Generate automated responses
- Deliver instructional support guides
- Improve customer experience
""")

    st.divider()

    st.subheader("🛠 Tech Stack")

    st.write("""
- Python
- Streamlit
- Ollama
- Local LLMs
- NLP
- Instructional Design
""")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.divider()

st.caption(
    "🚀 Built with Streamlit + Ollama + Local LLMs"
)