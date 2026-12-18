
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Read API configuration
api_key = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("OPENROUTER_MODEL", "openrouter/free")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY is missing from .env")

# Connect to OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def generate_answer(question, context):
    """Generate an answer using retrieved PDF information."""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer the user's question using only the "
                    "provided document context. If the answer is "
                    "not available, say you cannot find it in the document."
                ),
            },
            {
                "role": "user",
                "content": f"Document context:\n{context}\n\nQuestion:\n{question}",
            },
        ],
    )

    return response.choices[0].message.content
