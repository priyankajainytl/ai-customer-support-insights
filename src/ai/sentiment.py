def analyze_sentiment(text):
    text = text.lower()

    negative_words = [
        "not working", "error", "failed", "frustrated",
        "angry", "bad", "issue", "complaint"
    ]

    positive_words = [
        "good", "great", "resolved", "thank you",
        "happy", "excellent"
    ]

    if any(word in text for word in negative_words):
        return "Negative"

    elif any(word in text for word in positive_words):
        return "Positive"

    else:
        return "Neutral"


if __name__ == "__main__":
    sample = "I am very frustrated, my issue is still not resolved."
    print(analyze_sentiment(sample))