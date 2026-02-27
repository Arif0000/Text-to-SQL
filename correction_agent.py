from google import genai
import os
from dotenv import load_dotenv
import re

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def clean_sql(text):
    return re.sub(r"```sql|```", "", text).strip()

def fix_query(bad_sql, error_message, schema):

    prompt = f"""
The following SQL query failed.

Schema:
{schema}

SQL:
{bad_sql}

Error:
{error_message}

Fix the SQL query.
Only return corrected SELECT query.
No explanation.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return clean_sql(response.text)