import ollama

MODEL_NAME = "phi3:3.8b"


def generate_ai_response(text, category, sentiment):
    """
    Generate AI-powered customer support reply
    """

    prompt = f"""
You are a professional customer support assistant.

Generate a short, polite, and helpful response to the customer.

Guidelines:
- Be empathetic
- Be concise
- Maximum 3 sentences
- Mention next steps if possible

Category: {category}
Sentiment: {sentiment}

Customer Complaint:
{text}
"""

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        result = response["message"]["content"].strip()

        return result

    except Exception as e:
        print("⚠️ AI Response Error:", e)

        return fallback_response(category)


def fallback_response(category):
    """
    Rule-based fallback responses
    """

    responses = {
        "Billing": (
            "We understand your billing concern. "
            "Our billing team is reviewing the issue and will assist you shortly."
        ),

        "Technical Issue": (
            "We’re sorry you’re experiencing technical difficulties. "
            "Please try resetting your password or clearing your browser cache."
        ),

        "Refund": (
            "Your refund request has been received. "
            "Our support team will review it and update you soon."
        ),

        "Complaint": (
            "We apologize for the inconvenience. "
            "Our support team is looking into your concern."
        )
    }

    return responses.get(
        category,
        "Our support team will contact you shortly."
    )


# 🔹 Test block
if __name__ == "__main__":

    sample_text = (
        "I cannot log into my account even after resetting my password multiple times."
    )

    category = "Technical Issue"
    sentiment = "Negative"

    result = generate_ai_response(
        sample_text,
        category,
        sentiment
    )

    print("\n🤖 Generated Response:\n")
    print(result)