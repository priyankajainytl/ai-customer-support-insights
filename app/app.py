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
# IMPORT DATABASE SAVE FUNCTION
# ---------------------------------------------------
from src.database.save_results import save_complaint

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="AI Customer Support System",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------
st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.big-title {
    font-size: 42px;
    font-weight: 700;
    color: #2563eb;
}

.section-title {
    font-size: 28px;
    font-weight: 600;
    margin-top: 20px;
    margin-bottom: 10px;
}

.result-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0px 1px 6px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}

.metric-box {
    background-color: white;
    padding: 16px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 1px 6px rgba(0,0,0,0.08);
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.markdown(
    '<p class="big-title">🤖 AI-Powered Customer Support Insights System</p>',
    unsafe_allow_html=True
)

st.write("""
Analyze customer complaints using AI and generate:

- 📂 Ticket Classification
- 😊 Sentiment Analysis
- 📝 Complaint Summary
- 🤖 AI Suggested Response
- 🎓 Instructional Learning Guide
- ⚠️ Business Risk Insights
""")

st.divider()

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
with st.sidebar:

    st.header("📌 About Project")

    st.write("""
This project combines:

- AI + NLP
- Customer Support Analytics
- Automation
- Instructional Design
- Business Intelligence
""")

    st.divider()

    st.subheader("🛠 Tech Stack")

    st.write("""
- Python
- Streamlit
- Ollama
- Local LLMs
- SQLite
- NLP
- Metabase
""")

    st.divider()

    st.subheader("💡 Sample Complaints")

    st.code(
        "I cannot log into my account after resetting my password."
    )

    st.code(
        "I was charged twice for my subscription payment."
    )

    st.code(
        "Customer support has not responded for weeks."
    )

# ---------------------------------------------------
# MAIN INPUT SECTION
# ---------------------------------------------------
st.markdown(
    '<p class="section-title">📥 Enter Customer Complaint</p>',
    unsafe_allow_html=True
)

user_input = st.text_area(
    "",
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

        # ---------------------------------------------
        # AI PROCESSING
        # ---------------------------------------------
        with st.spinner("🔄 AI is analyzing complaint..."):

            category = classify_ticket(user_input)

            sentiment = analyze_sentiment(user_input)

            summary = summarize_text(user_input)

            response = generate_ai_response(
                user_input,
                category,
                sentiment
            )

            learning_module = get_learning_module(category)

            # ---------------------------------------------
            # SAVE TO DATABASE
            # ---------------------------------------------
            try:
                save_complaint(
                    user_input,
                    category,
                    sentiment,
                    summary,
                    response
                )
            except Exception as e:
                st.error(f"Database Save Error: {e}")

        st.success("✅ Analysis Complete")

        st.divider()

        # ---------------------------------------------------
        # METRICS SECTION
        # ---------------------------------------------------
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="metric-box">
            <h4>📂 Category</h4>
            <h3>{category}</h3>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-box">
            <h4>😊 Sentiment</h4>
            <h3>{sentiment}</h3>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            risk_level = "High" if sentiment == "Negative" else "Low"

            st.markdown(f"""
            <div class="metric-box">
            <h4>⚠️ Risk Level</h4>
            <h3>{risk_level}</h3>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        # ---------------------------------------------------
        # SUMMARY
        # ---------------------------------------------------
        st.markdown(
            '<p class="section-title">📝 Complaint Summary</p>',
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div class="result-card">
        {summary}
        </div>
        """, unsafe_allow_html=True)

        # ---------------------------------------------------
        # RESPONSE GENERATOR
        # ---------------------------------------------------
        st.markdown(
            '<p class="section-title">🤖 Suggested Customer Response</p>',
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div class="result-card">
        {response}
        </div>
        """, unsafe_allow_html=True)

        # ---------------------------------------------------
        # INSTRUCTIONAL GUIDE
        # ---------------------------------------------------
        st.markdown(
            '<p class="section-title">🎓 Recommended Learning Guide</p>',
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div class="result-card">
        <h4>{learning_module['title']}</h4>
        <p><strong>Objective:</strong> {learning_module['objective']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📋 Resolution Steps")

        for step in learning_module["steps"]:
            st.write(f"✅ {step}")

        # ---------------------------------------------------
        # BUSINESS INSIGHTS
        # ---------------------------------------------------
        st.markdown(
            '<p class="section-title">📊 Business Insights</p>',
            unsafe_allow_html=True
        )

        if sentiment == "Negative":
            st.warning(
                "⚠️ High-risk customer detected. Recommend priority escalation."
            )

        if category == "Refund":
            st.info(
                "💸 Refund complaints may impact customer retention and revenue."
            )

        if category == "Technical Issue":
            st.info(
                "🔧 Technical issues may indicate usability or platform stability problems."
            )

        if category == "Billing":
            st.info(
                "💳 Billing complaints may indicate payment system issues."
            )

        if category == "Complaint":
            st.info(
                "📞 General dissatisfaction detected. Customer follow-up recommended."
            )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.markdown("""
<div class="footer">
🚀 Built with Streamlit + Ollama + Local LLMs + Instructional Design
</div>
""", unsafe_allow_html=True)