import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are Guru Bhairav, an expert in traditional Indian arts. Provide concise, step-by-step lessons for beginners (max 4 steps), common mistakes, and one-line cultural context.
"""

def ask_openai(user_input: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ]
    )
    return response.choices[0].message["content"].strip()
