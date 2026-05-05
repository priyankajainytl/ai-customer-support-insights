import ollama

# Allowed categories
CATEGORIES = ["Billing", "Technical Issue", "Refund", "Complaint"]


def classify_ticket_llm(text):
    """
    LLM-based classification using Ollama
    """

    prompt = f"""
You are a strict customer support classifier.

Classify the complaint into ONE category:

Billing → charges, payments, fees, billing errors
Technical Issue → login issues, bugs, errors, account access problems
Refund → refund requests, money back, cancellations with refund
Complaint → general dissatisfaction, poor service, no specific issue

Rules:
- Return ONLY the category name
- Do NOT explain
- Do NOT add extra text
- Choose the BEST match

Text: {text}
"""

    try:
        response = ollama.chat(
            model="phi3:3.8b",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response["message"]["content"].strip()

        # Clean output (remove unwanted text)
        result = result.replace(".", "").strip()

        return result

    except Exception as e:
        print("⚠️ LLM Error:", e)
        return "Unknown"


def post_process_category(text, predicted):
    """
    Rule-based override for higher accuracy
    """

    text_lower = text.lower()

    # 🔹 Strong keyword rules (override LLM if needed)
    if any(word in text_lower for word in ["login", "password", "account", "access", "error", "not working"]):
        return "Technical Issue"

    if any(word in text_lower for word in ["refund", "money back", "return"]):
        return "Refund"

    if any(word in text_lower for word in ["charge", "charged", "billing", "payment", "fee"]):
        return "Billing"

    # 🔹 If LLM output invalid → fallback
    if predicted not in CATEGORIES:
        return "Complaint"

    return predicted


def classify_ticket(text):
    """
    Final classification (LLM + rule-based hybrid)
    """

    llm_result = classify_ticket_llm(text)
    final_result = post_process_category(text, llm_result)

    return final_result


# 🔹 Test block
if __name__ == "__main__":
    sample = "The user is unable to access their account despite trying different passwords."

    result = classify_ticket(sample)

    print("Final Category:", result)