import pandas as pd
from db_config import get_connection

def execute_query(sql):

    conn = get_connection()
    df = pd.read_sql(sql, conn)
    conn.close()

    return df