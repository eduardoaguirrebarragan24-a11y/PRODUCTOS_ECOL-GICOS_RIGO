"""Persistencia SQLite. El árbol ABB se reconstruye desde este repositorio."""

import sqlite3
from pathlib import Path

from models.product import Product


class SQLiteProductRepository:
    def __init__(self, database_path="data/products.db"):
        self.database_path = str(database_path)
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize_database()

    def _connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize_database(self):
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    code TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    brand TEXT NOT NULL,
                    price REAL NOT NULL CHECK(price >= 0),
                    stock INTEGER NOT NULL CHECK(stock >= 0),
                    eco_description TEXT NOT NULL DEFAULT ''
                )
                """
            )

    def add(self, product):
        with self._connect() as connection:
            connection.execute(
                """INSERT INTO products
                   (code, name, category, brand, price, stock, eco_description)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    product.code,
                    product.name,
                    product.category,
                    product.brand,
                    product.price,
                    product.stock,
                    product.eco_description,
                ),
            )

    def find(self, code):
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM products WHERE code = ? COLLATE NOCASE",
                (str(code).strip(),),
            ).fetchone()
        return Product.from_row(row) if row else None

    def delete(self, code):
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM products WHERE code = ? COLLATE NOCASE",
                (str(code).strip(),),
            )
            return cursor.rowcount > 0

    def get_all(self):
        """Devuelve orden de inserción para reconstruir la misma forma del ABB."""
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM products ORDER BY id ASC"
            ).fetchall()
        return [Product.from_row(row) for row in rows]
