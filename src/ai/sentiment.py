try:
    from .ollama_client import chat_with_ollama
except ImportError:
    from ollama_client import chat_with_ollama

SENTIMENTS = ["Positive", "Neutral", "Negative"]


def parse_sentiment_result(result):
    cleaned = result.strip().strip(' "\'.:;,-').lower()

    for sentiment in SENTIMENTS:
        if cleaned == sentiment.lower():
            return sentiment

    result_lower = result.lower()
    for sentiment in SENTIMENTS:
        if sentiment.lower() in result_lower:
            return sentiment

    return None


def fallback_sentiment(text):
    text_lower = text.lower()

    negative_keywords = [
        "angry",
        "bad",
        "broken",
        "cancel",
        "complaint",
        "disappointed",
        "error",
        "failed",
        "frustrated",
        "hate",
        "issue",
        "not working",
        "poor",
        "problem",
        "terrible",
        "unable",
        "unhappy",
        "upset",
        "worst",
    ]
    positive_keywords = [
        "amazing",
        "awesome",
        "excellent",
        "good",
        "great",
        "happy",
        "helpful",
        "love",
        "perfect",
        "satisfied",
        "thanks",
        "thank you",
    ]

    if any(keyword in text_lower for keyword in negative_keywords):
        return "Negative"

    if any(keyword in text_lower for keyword in positive_keywords):
        return "Positive"

    return "Neutral"


def analyze_sentiment(text):
    prompt = f"""
Classify sentiment as Positive, Neutral, or Negative.

Return ONLY one word.

Text: {text}
"""

    try:
        response = chat_with_ollama(prompt)

        result:str = response["message"]["content"].strip()
        sentiment = parse_sentiment_result(result)

        if sentiment is None:
            print("Unexpected sentiment result:", result)
            return fallback_sentiment(text)

        return sentiment

    except Exception as e:
        print("Error:", e)
        return fallback_sentiment(text)


if __name__ == "__main__":
    print(analyze_sentiment("I am very frustrated, this is not working"))
