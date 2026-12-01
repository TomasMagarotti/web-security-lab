# Security Analysis: SQL Injection

## 1. Overview

This document analyzes a SQL Injection vulnerability in a locally developed web application built with Python, Flask and SQLite.

The objective is to understand how insecure SQL query construction can allow user input to modify database queries.

The vulnerability was reproduced in a controlled local environment using Burp Suite Community Edition.

## 2. Lab Environment

The application uses the following technologies:

- Python
- Flask
- SQLite
- Burp Suite Community Edition

The application exposes two endpoints:

| Endpoint | Description |
|---|---|
| `/products` | Secure implementation using parameterized SQL queries |
| `/products-vulnerable` | Intentionally vulnerable implementation |

The database contains six sample products. Five are published and one is intentionally marked as unreleased.

This allows us to compare the behavior of the secure and vulnerable implementations.

## 3. Root Cause

The vulnerability originates from the direct insertion of user-controlled input into an SQL query.

In the vulnerable endpoint, the category parameter is inserted into the SQL statement using a Python f-string.

This allows user input to alter the structure and logic of the SQL query instead of being treated exclusively as data.

## 4. Vulnerable Implementation

The vulnerable endpoint retrieves the category parameter directly from the HTTP request:

```python
category = request.args.get("category", "")
```

The application then builds the SQL query using a Python f-string:

```python
query = f"""
    SELECT id, name, category, price
    FROM products
    WHERE category = '{category}' AND released = 1
    ORDER BY id
"""
```

The query is executed directly:

```python
rows = connection.execute(query).fetchall()
```

Because user-controlled input is inserted directly into the SQL statement, an attacker can manipulate the query logic through specially crafted input.

The database may then execute a different query than the developer originally intended.

## 5. Exploitation

The vulnerability was reproduced locally using Burp Suite Community Edition.

The following HTTP request was sent to the vulnerable endpoint:

```http
GET /products-vulnerable?category=Pets%27%20OR%201%3D1--%20 HTTP/1.1
Host: 127.0.0.1:5000
```

The application decoded the URL parameter and inserted its value directly into the SQL query.

The injected condition changed the original query logic:

- `OR 1=1` introduced a condition that is always true.
- `--` commented out the remaining condition on that SQL line.

As a result, the database returned all six products, including the product marked as unreleased.

### Impact
The attack bypasses the application's published-product filter by modifying the SQL query logic.

The same input was tested against the secure endpoint:

```http
GET /products?category=Pets%27%20OR%201%3D1--%20 HTTP/1.1
Host: 127.0.0.1:5000
```

The secure endpoint returned an empty JSON array:

```json
[]
```

This confirmed that the parameterized query treated the injected string as a literal value rather than SQL instructions.

## 6. Secure Implementation

The secure endpoint prevents this SQL Injection vulnerability by using parameterized SQL queries.

The secure endpoint uses placeholders instead of directly inserting user-controlled input into the SQL statement.

```python
rows = connection.execute(
    """
    SELECT id, name, category, price
    FROM products
    WHERE category = ? AND released = ?
    ORDER BY id
    """,
    (category, 1)
).fetchall()
```

The SQL statement and the parameter values are passed separately.

This ensures that user input is treated as data rather than being interpreted as part of the SQL query structure.

## 7. Security Lessons

This exercise demonstrated:

- How SQL Injection vulnerabilities can occur through insecure query construction.
- How HTTP parameters can influence backend behavior.
- How Burp Suite can be used to inspect and modify HTTP requests.
- Why parameterized SQL queries are essential for preventing SQL Injection.
- Why security vulnerabilities should be reproduced only in controlled environments.

## 8. Conclusion

This exercise demonstrated how insecure SQL query construction can introduce SQL Injection vulnerabilities.

By comparing both implementations, the importance of parameterized queries became clear.

Burp Suite was used to inspect and modify HTTP requests, allowing the vulnerability to be reproduced and analyzed in a controlled local environment.

This project reinforced the importance of secure coding practices and understanding how backend applications interact with databases.
