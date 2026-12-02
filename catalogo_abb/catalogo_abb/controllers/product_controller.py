"""Controlador: coordina validación, árbol binario y persistencia."""

import sqlite3

from models.binary_search_tree import BinarySearchTree
from models.product import Product


class ProductController:
    def __init__(self, repository):
        self.repository = repository
        self.tree = BinarySearchTree()
        # El ABB se reconstruye con el orden en que se registraron los productos.
        for product in self.repository.get_all():
            self.tree.insert(product)

    def add_product(self, data):
        try:
            product = Product.create(
                code=data.get("code", ""),
                name=data.get("name", ""),
                category=data.get("category", ""),
                brand=data.get("brand", ""),
                price=data.get("price", ""),
                stock=data.get("stock", ""),
                eco_description=data.get("eco_description", ""),
            )
            if self.tree.search(product.code):
                return False, "Ya existe un producto con ese código."
            # Se guarda primero. Si SQLite rechaza el código, el árbol no cambia.
            self.repository.add(product)
            self.tree.insert(product)
            return True, "Producto agregado correctamente."
        except ValueError as error:
            return False, str(error)
        except sqlite3.IntegrityError:
            return False, "Ya existe un producto con ese código."
        except sqlite3.Error:
            return False, "No fue posible guardar el producto en la base de datos."

    def search_product(self, code):
        code = str(code or "").strip()
        if not code:
            return None
        return self.tree.search(code)

    def delete_product(self, code):
        code = str(code or "").strip()
        if not code:
            return False, "Escribe el código del producto que deseas eliminar."
        product = self.tree.search(code)
        if product is None:
            return False, "No se encontró un producto con ese código."
        try:
            if self.repository.delete(code):
                self.tree.delete(code)
                return True, "Producto eliminado correctamente."
            return False, "El producto no existe en la base de datos."
        except sqlite3.Error:
            return False, "No fue posible eliminar el producto de la base de datos."

    def list_products(self):
        return self.tree.inorder()

    def get_traversals(self):
        return {
            "inorder": self.tree.inorder(),
            "preorder": self.tree.preorder(),
            "postorder": self.tree.postorder(),
        }
