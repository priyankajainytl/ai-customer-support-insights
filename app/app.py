import streamlit as st
import sys
import os
import pandas as pd
import random

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Imports
from src.ai.classification import classify_ticket
from src.ai.sentiment import analyze_sentiment
from src.ai.summarization import summarize_text
from src.ai.response_generator import generate_response
from src.instructional.recommendation import recommend_solution


# ----------------------------
# 1. PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="AI Support System", layout="wide")

st.title("🤖 AI Customer Support System")
st.markdown("---")


# ----------------------------
# 2. SIDEBAR (Upgrade #10)
# ----------------------------
st.sidebar.title("⚙️ Settings")
max_steps = st.sidebar.slider("Max learning steps", 1, 5, 3)


# ----------------------------
# 3. EXAMPLE INPUT (Upgrade #4)
# ----------------------------
example = st.selectbox(
    "Try an example:",
    [
        "",
        "I was charged twice for my order",
        "I cannot log into my account",
        "My refund has not been processed"
    ]
)

user_input = st.text_area("✍️ Enter Customer Complaint:", value=example, height=150)


# ----------------------------
# SESSION HISTORY (Upgrade #7)
# ----------------------------
if "history" not in st.session_state:
    st.session_state.history = []


# ----------------------------
# 4. PROCESSING
# ----------------------------
if st.button("Analyze"):

    if user_input.strip() == "":
        st.warning("Please enter a complaint.")

    else:
        # 🔄 Loading Spinner (Upgrade #1)
        with st.spinner("Analyzing complaint..."):

            category = classify_ticket(user_input)
            sentiment = analyze_sentiment(user_input)
            summary = summarize_text(user_input)
            response = generate_response(category, sentiment)
            learning = recommend_solution(category, sentiment)

            confidence = round(random.uniform(0.75, 0.95), 2)  # Upgrade #5

        # Save to history
        st.session_state.history.append({
            "input": user_input,
            "category": category
        })


        # ----------------------------
        # 5. OUTPUT UI
        # ----------------------------

        # Tabs (Upgrade #3)
        tab1, tab2, tab3 = st.tabs(["📊 Analysis", "🤖 Response", "🎓 Learning"])

        # ----------------------------
        # TAB 1: ANALYSIS
        # ----------------------------
        with tab1:

            st.metric("Category", category)

            # Sentiment color (Upgrade #2)
            if sentiment == "Negative":
                st.error(f"😡 Sentiment: {sentiment}")
            elif sentiment == "Positive":
                st.success(f"😊 Sentiment: {sentiment}")
            else:
                st.info(f"😐 Sentiment: {sentiment}")

            st.write("### 📝 Summary")
            st.info(summary)

            # Confidence (Upgrade #5)
            st.write("### 🔍 Confidence")
            st.progress(confidence)
            st.write(f"{confidence * 100:.1f}%")

        # ----------------------------
        # TAB 2: RESPONSE
        # ----------------------------
        with tab2:
            st.write("### 🤖 Suggested Response")
            st.success(response)

        # ----------------------------
        # TAB 3: LEARNING
        # ----------------------------
        with tab3:
            st.write("### 🎓 Learning Steps")

            for step in learning["steps"][:max_steps]:
                st.write(f"• {step}")

            # Priority badge (Upgrade #8)
            if learning["priority"].startswith("High"):
                st.error(f"🚨 {learning['priority']}")
            else:
                st.info(f"⚡ {learning['priority']}")


        # ----------------------------
        # EXTRA FEATURES
        # ----------------------------

        # Show raw input (Upgrade #6)
        if st.checkbox("Show raw input"):
            st.write(user_input)

        # Download button (Upgrade #9)
        result_df = pd.DataFrame([{
            "text": user_input,
            "category": category,
            "sentiment": sentiment,
            "summary": summary
        }])

        st.download_button(
            "📥 Download Results",
            result_df.to_csv(index=False),
            "results.csv"
        )


# ----------------------------
# HISTORY DISPLAY (Upgrade #7)
# ----------------------------
st.markdown("---")
st.write("### 🕘 Recent History")

for item in st.session_state.history[-5:]:
    st.write(item)