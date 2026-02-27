def validate_query(query):

    blocked_keywords = [
        "INSERT", "UPDATE", "DELETE",
        "DROP", "ALTER", "TRUNCATE",
        "CREATE", "GRANT"
    ]

    query_upper = query.upper()

    if not query_upper.startswith("SELECT"):
        return False

    for word in blocked_keywords:
        if word in query_upper:
            return False

    return True