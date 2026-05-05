try:
    from .ollama_client import chat_with_ollama
except ImportError:
    from ollama_client import chat_with_ollama

SENTIMENTS = ["Positive", "Neutral", "Negative"]

def analyze_sentiment(text):
    prompt = f"""
Classify sentiment as Positive, Neutral, or Negative.

Return ONLY one word.

Text: {text}
"""

    try:
        response = chat_with_ollama(prompt)

        result = response["message"]["content"].strip()

        if result not in SENTIMENTS:
            return "Neutral"

        return result

    except Exception as e:
        print("Error:", e)
        return "Neutral"


if __name__ == "__main__":
    print(analyze_sentiment("I am very frustrated, this is not working"))
