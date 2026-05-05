import os
import sys

from dotenv import load_dotenv

try:
    from openai import APIConnectionError, AuthenticationError, OpenAI, OpenAIError, RateLimitError
except ModuleNotFoundError:
    print("Missing dependency: openai")
    print("Install dependencies with: python -m pip install -r requirements.txt")
    sys.exit(1)

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("Missing OPENAI_API_KEY. Add it to your .env file.")
    sys.exit(1)

client = OpenAI(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Classify: I was charged twice for my order."}
        ],
    )
except RateLimitError as exc:
    error = getattr(exc, "body", {}).get("code")
    if error == "insufficient_quota":
        print("OpenAI API error: insufficient quota.")
        print("Check your OpenAI billing/credits, then run this again.")
    else:
        print(f"OpenAI API rate limit error: {exc}")
    sys.exit(1)
except AuthenticationError:
    print("OpenAI API error: authentication failed.")
    print("Check that OPENAI_API_KEY in .env is valid.")
    sys.exit(1)
except APIConnectionError:
    print("OpenAI API error: could not connect to the API.")
    print("Check your internet connection and try again.")
    sys.exit(1)
except OpenAIError as exc:
    print(f"OpenAI API error: {exc}")
    sys.exit(1)

print(response.choices[0].message.content)
