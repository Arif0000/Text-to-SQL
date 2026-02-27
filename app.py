from fastapi import FastAPI
from pydantic import BaseModel
from schema_extractor import get_schema
from query_planner import plan_query
from text_to_sql import generate_sql
from validator import validate_query
from query_executor import execute_query
from correction_agent import fix_query
from logger import log_query

app = FastAPI()

class QueryRequest(BaseModel):
    question: str

@app.post("/query")
def process_query(request: QueryRequest):

    schema = get_schema()

    plan = plan_query(request.question, schema)

    sql_query = generate_sql(request.question, schema, plan)

    if not validate_query(sql_query):
        return {"error": "Unsafe query detected"}

    try:
        result = execute_query(sql_query)
        log_query(request.question, sql_query, "success")
        return {
            "question": request.question,
            "sql": sql_query,
            "plan": plan,
            "data": result.to_dict(orient="records")
        }

    except Exception as e:

        corrected_sql = fix_query(sql_query, str(e), schema)

        try:
            result = execute_query(corrected_sql)
            log_query(request.question, corrected_sql, "corrected")
            return {
                "question": request.question,
                "sql": corrected_sql,
                "corrected": True,
                "data": result.to_dict(orient="records")
            }
        except Exception as final_error:
            log_query(request.question, sql_query, "failed")
            return {"error": str(final_error)}