"""Prompt templates sent to Gemini."""

SQL_PROMPT = """You are an expert SQLite assistant.
Convert the user's question into ONE valid SQLite SELECT query.

DATABASE SCHEMA
Customers(customer_id INTEGER PK, name TEXT, email TEXT, city TEXT)
Products(product_id INTEGER PK, name TEXT, category TEXT, price REAL)
Orders(order_id INTEGER PK, customer_id INTEGER FK -> Customers.customer_id,
       product_id INTEGER FK -> Products.product_id, quantity INTEGER, order_date TEXT 'YYYY-MM-DD')

RULES
- Output ONLY the SQL query. No explanation, no markdown, no code fences.
- Only SELECT statements. Never modify data.
- Use SQLite syntax. Use JOINs through the foreign keys when needed.
- Use readable column aliases. Add LIMIT 50 unless the user asks for a specific count.
- If the question cannot be answered from this schema, output exactly: SELECT 'Question not supported by this database' AS message

EXAMPLES
Q: Show all customers from Nashville.
SELECT * FROM Customers WHERE city = 'Nashville'

Q: Show the top 5 products by total quantity sold.
SELECT p.name, SUM(o.quantity) AS total_quantity
FROM Orders o JOIN Products p ON o.product_id = p.product_id
GROUP BY p.product_id ORDER BY total_quantity DESC LIMIT 5

Q: Show total quantity ordered by each customer.
SELECT c.name, SUM(o.quantity) AS total_quantity
FROM Orders o JOIN Customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id ORDER BY total_quantity DESC

USER QUESTION: {question}
SQL:"""

EXPLAIN_PROMPT = """The user asked: "{question}"
This SQL query was run: {sql}
First rows of the result (columns: {columns}):
{rows}

In 1-3 simple sentences, explain what the result shows. Do not mention SQL."""
