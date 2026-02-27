from text_to_sql import generate_sql

schema = """
users(
    user_id, 
    name, 
    email
)

interests(
    interest_id, 
    interest_name
)

products(
    product_id, 
    product_name, 
    category, 
    price
)

orders(
    order_id, 
    user_id → users(user_id), 
    order_date
)

order_items(
    item_id, 
    order_id → orders(order_id), 
    product_id → products(product_id), 
    quantity
)
"""

query = "Show all users"

sql = generate_sql(query, schema)

print(sql)