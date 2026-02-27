from google import genai
import os
from dotenv import load_dotenv
import re

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def clean_sql(text):
    return re.sub(r"```sql|```", "", text).strip()

def generate_sql(user_query, schema, plan):

    prompt = f"""
You are a strict PostgreSQL expert.

Schema:
{schema}

Query Plan:
{plan}

Generate a correct SQL SELECT query.
Rules:
- Only SELECT
- Use exact column names from schema
- No markdown
- No explanation

User Question:
{user_query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return clean_sql(response.text)