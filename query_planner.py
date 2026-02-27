from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def plan_query(user_query, schema):

    prompt = f"""
You are a database query planner.

Schema:
{schema}

User Question:
{user_query}

Explain briefly:
1. Which tables are needed
2. How they should be joined
3. What filters or aggregations are required

Be concise.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()