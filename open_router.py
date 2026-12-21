import os
from pathlib import Path

from dotenv import load_dotenv
from openrouter import OpenRouter

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
if not api_key:
    raise RuntimeError(
        "Set OPENROUTER_API_KEY in the environment or the repository root .env file."
    )

with OpenRouter(api_key=api_key) as client:
    response = client.responses.send(
        model="~openai/gpt-sol-latest",
        input="What is the meaning of life?",
        max_output_tokens=1000,
    )

    if response.status != "completed":
        message = response.error.message if response.error else f"Response ended as {response.status}"
        raise RuntimeError(message)

    text = "".join(
        part.text
        for item in response.output if item.type == "message"
        for part in item.content if part.type == "output_text"
    )
    if not text:
        # A completed response can still carry no text. Handle it instead of showing a blank.
        raise RuntimeError(f"Empty reply (response {response.id})")
    print(text)
