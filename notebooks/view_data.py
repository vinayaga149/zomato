from database import get_connection

conn = get_connection()
cursor = conn.cursor(dictionary=True)

query = """
SELECT *
FROM orders
LIMIT 10
"""

cursor.execute(query)

rows = cursor.fetchall()

print("Orders data:")
print("-" * 50)

for row in rows:
    print(row)

cursor.close()
conn.close()