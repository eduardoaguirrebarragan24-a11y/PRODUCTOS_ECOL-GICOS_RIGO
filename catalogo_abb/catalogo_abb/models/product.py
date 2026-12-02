"""Entidad Producto: concentra los datos y reglas básicas de validación."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Product:
    code: str
    name: str
    category: str
    brand: str
    price: float
    stock: int
    eco_description: str = ""

    @classmethod
    def create(cls, code, name, category, brand, price, stock, eco_description=""):
        """Construye un producto validando y normalizando sus datos."""
        code = str(code).strip().upper()
        name = str(name).strip()
        category = str(category).strip()
        brand = str(brand).strip()
        eco_description = str(eco_description).strip()

        if not code:
            raise ValueError("El código del producto es obligatorio.")
        if len(code) > 30:
            raise ValueError("El código no debe superar 30 caracteres.")
        if not name:
            raise ValueError("El nombre del producto es obligatorio.")
        if not category:
            raise ValueError("La categoría es obligatoria.")
        if not brand:
            raise ValueError("La marca es obligatoria.")

        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un número válido.")
        if not math.isfinite(price) or price < 0:
            raise ValueError("El precio debe ser un número finito y no negativo.")

        try:
            stock = int(stock)
        except (TypeError, ValueError):
            raise ValueError("La existencia debe ser un número entero.")
        if stock < 0:
            raise ValueError("La existencia no puede ser negativa.")

        return cls(
            code=code,
            name=name,
            category=category,
            brand=brand,
            price=price,
            stock=stock,
            eco_description=eco_description,
        )

    @classmethod
    def from_row(cls, row):
        """Convierte una fila de SQLite en un objeto Producto."""
        return cls(
            code=row["code"],
            name=row["name"],
            category=row["category"],
            brand=row["brand"],
            price=float(row["price"]),
            stock=int(row["stock"]),
            eco_description=row["eco_description"] or "",
        )
