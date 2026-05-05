def classify_ticket(text):
    text = text.lower()

    if any(word in text for word in ["refund", "money back", "return"]):
        return "Refund"

    elif any(word in text for word in ["charge", "billing", "payment", "charged"]):
        return "Billing"

    elif any(word in text for word in ["error", "login", "failed", "issue", "bug"]):
        return "Technical Issue"

    else:
        return "Complaint"


if __name__ == "__main__":
    sample = "I was charged twice for my subscription."
    print(classify_ticket(sample))