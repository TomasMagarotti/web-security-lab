from pathlib import Path
import sqlite3
from flask import Flask, request

app = Flask(__name__)

DB_PATH = Path(__file__).resolve().parent / "products.db"


@app.get("/")
def home():
    return {
        "message": "Backend conectado a SQLite",
        "endpoints": [
            "/products",
            "/products?category=Pets",
            "/products-vulnerable",
            "/products-vulnerable?category=Pets"
        ]
    }


# RUTA SEGURA: consulta SQL parametrizada
@app.get("/products")
def list_products():
    category = request.args.get("category", "").strip()

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        if category:
            rows = connection.execute(
                """
                SELECT id, name, category, price
                FROM products
                WHERE category = ? AND released = ?
                ORDER BY id
                """,
                (category, 1)
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT id, name, category, price
                FROM products
                WHERE released = ?
                ORDER BY id
                """,
                (1,)
            ).fetchall()

        products = [dict(row) for row in rows]

    finally:
        connection.close()

    return products


# INTENTIONALLY VULNERABLE: educational use only.
# NEVER deploy this endpoint in a public environment.
@app.get("/products-vulnerable")
def list_products_vulnerable():
    category = request.args.get("category", "")

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        query = f"""
            SELECT id, name, category, price
            FROM products
            WHERE category = '{category}' AND released = 1
            ORDER BY id
        """

        rows = connection.execute(query).fetchall()
        products = [dict(row) for row in rows]

    finally:
        connection.close()

    return products


if __name__ == "__main__":
    app.run(debug=False)
