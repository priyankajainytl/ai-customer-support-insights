import os

from dotenv import load_dotenv


DEFAULT_MODEL = "phi3:3.8b"

load_dotenv()


def get_ollama_model():
    return os.getenv("OLLAMA_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL


def chat_with_ollama(prompt):
    model = get_ollama_model()

    try:
        import ollama

        return ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
    except ModuleNotFoundError as exc:
        if exc.name == "ollama":
            raise RuntimeError(
                "Missing dependency: ollama. "
                "Install dependencies with `python -m pip install -r requirements.txt`."
            ) from exc

        raise
    except Exception as exc:
        message = str(exc)

        if "not found" in message.lower() or "status code: 404" in message:
            raise RuntimeError(
                f"Ollama model '{model}' is not installed. "
                f"Run `ollama pull {model}` or set OLLAMA_MODEL to a model from `ollama list`."
            ) from exc

        raise
