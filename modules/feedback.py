print("USING NEW FEEDBACK.PY")
from google import genai
import re

client = genai.Client(api_key="API_KEY")

def evaluate_answer(topic, transcript):

    prompt = f"""
You are an expert technical interviewer.

Topic: {topic}

Student Answer:
{transcript}

Evaluate the answer.

Return exactly in this format:

Score: 85

Strengths:
...

Weaknesses:
...

Missing Concepts:
...

Suggestions:
...
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        feedback = response.text

        match = re.search(r"Score:\s*(\d+)", feedback)

        score = int(match.group(1)) if match else 0

        return score, feedback

    except Exception as e:
        return 0, f"Gemini API Error: {e}"