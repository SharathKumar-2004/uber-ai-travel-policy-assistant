
import os
from dotenv import load_dotenv
from google import genai

from src.retrieval import search_policy

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

MODEL_NAME  = "gemini-3.5-flash-lite"


def build_context(results):

    context_parts = []

    for result in results:
        source = result["metadata"]["source"]
        content = result["content"]

        context_parts.append(
            f"Source: {source}\nPolicy content: {content}"
        )

    return "\n\n".join(context_parts)



def generate_answer(question):

    results = search_policy(
        question,
        top_k=3,
        min_score=0.40
    )

    # Abstain when no relevant policy evidence is found
    if not results:
        return {
            "answer": (
                "I couldn't find relevant information in the "
                "available company policy documents. "
                "Please check with the appropriate HR or travel team."
            ),
            "sources": []
        }

    context = build_context(results)

    prompt = f"""
You are a corporate travel policy assistant.

Answer the employee's question using ONLY the policy context below.

STRICT RULES:
1. Never invent company policies.
2. Never use general knowledge to fill missing policy information.
3. Preserve all limits, conditions and exceptions.
4. If the context does not answer the question, say that
   the available policies do not specify the information.
5. Do not assume an approval has been granted.
6. Mention the source filename for your answer.

POLICY CONTEXT:
{context}

EMPLOYEE QUESTION:
{question}

ANSWER:
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    sources = list({
        result["metadata"]["source"]
        for result in results
    })

    return {
        "answer": response.text,
        "sources": sources
    }
