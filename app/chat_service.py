from google import genai
from dotenv import load_dotenv
from app.orchestrator import execute
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_llm(question: str) -> str:
    try:
        context = execute(question)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""
            Answer the question based only
            on the provided context.

            Question:
            {question}

            Context:
            {context}
            """
        )

        return response.text

    except Exception as e:
        return f"Error calling Gemini: {str(e)}"
