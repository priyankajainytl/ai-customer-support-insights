def summarize_text(text):
    # simple rule: take first sentence
    sentences = text.split(".")
    summary = sentences[0]

    return summary.strip()


if __name__ == "__main__":
    sample = "I cannot log into my account. I tried resetting password multiple times."
    print(summarize_text(sample))