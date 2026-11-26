# Web Security Lab

A local educational project built with Python, Flask and SQLite to
understand web application security and SQL Injection vulnerabilities.

## Project Overview

This project demonstrates how a web application communicates with
a database and how insecure SQL queries can introduce security
vulnerabilities.

It includes two endpoints:

- `/products`: Secure endpoint using parameterized SQL queries.
- `/products-vulnerable`: Intentionally vulnerable endpoint used
  to demonstrate SQL Injection.

The project was developed for educational purposes in a controlled
local environment.

## Technologies

- Python 3
- Flask
- SQLite
- SQL
- Burp Suite Community Edition

## Project Structure

```text
web-security-lab/
│
├── app.py
├── init_db.py
├── requirements.txt
├── .gitignore
└── README.md
```

The database (`products.db`) is generated locally and is not included
in the repository.

## Installation

Clone the repository:

```bash
git clone https://github.com/TomasMagarotti/web-security-lab.git
cd web-security-lab
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Initialize the database:

```bash
python init_db.py
```

Run the application:

```bash
python app.py
```

The application will be available at:

http://127.0.0.1:5000

## Available Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information |
| `/products` | Returns published products |
| `/products?category=Pets` | Filters products by category |
| `/products-vulnerable` | Intentionally vulnerable SQL query |

## Security Demonstration

The secure endpoint uses parameterized queries:

```python
connection.execute(
    "SELECT id, name FROM products WHERE category = ?",
    (category,)
)
```

The vulnerable endpoint uses an f-string to construct SQL dynamically:

```python
query = f"""
    SELECT id, name, category, price
    FROM products
    WHERE category = '{category}' AND released = 1
"""
```

This allows user input to modify the SQL query structure.

The vulnerability was reproduced and analyzed locally using
Burp Suite Community Edition.

## Security Notice

The `/products-vulnerable` endpoint is intentionally insecure
and exists exclusively for educational purposes.

Do not deploy this application in a public or production environment
while the vulnerable endpoint is enabled.

## Learning Objectives

- Understand the relationship between a Flask backend and an SQLite
database.
- Work with HTTP requests and responses.
- Identify insecure SQL query construction.
- Understand SQL Injection.
- Compare vulnerable and parameterized SQL queries.
- Inspect and modify HTTP requests using Burp Suite.
