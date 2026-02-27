from db_config import get_connection

def get_schema():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT table_name, column_name
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    conn.close()

    schema_dict = {}

    for table, column in rows:
        if table not in schema_dict:
            schema_dict[table] = []
        schema_dict[table].append(column)

    # Convert to readable format
    schema_text = ""
    for table, columns in schema_dict.items():
        schema_text += f"{table}({', '.join(columns)})\n"

    return schema_text