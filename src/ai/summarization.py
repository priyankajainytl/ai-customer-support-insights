try:
    from .ollama_client import chat_with_ollama
except ImportError:
    from ollama_client import chat_with_ollama

def summarize_text(text):
    prompt = f"""
Summarize this complaint in one short sentence:

Text: {text}
"""

    try:
        response = chat_with_ollama(prompt)

        return response["message"]["content"].strip()

    except Exception as e:
        print("Error:", e)
        return "Summary unavailable"


if __name__ == "__main__":
    print(summarize_text("I cannot log in even after resetting my password multiple times"))
