import datetime

def log_query(question, sql, status):

    with open("query_logs.txt", "a") as f:
        f.write(f"\n[{datetime.datetime.now()}]")
        f.write(f"\nQuestion: {question}")
        f.write(f"\nSQL: {sql}")
        f.write(f"\nStatus: {status}\n")