
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def generate_answer(question, retrieved_docs):

    context = "\n\n".join(
        item["chunk"]["text"]
        for item in retrieved_docs
    )

    prompt = f"""
    Answer the question using ONLY the provided context.

    If the answer is not available, say:
    "The information is not available in the documents."

    If information is incomplete, explain what is missing.

    If documents contain conflicting information,
    clearly mention both sources and their differences.

    Do not invent information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
