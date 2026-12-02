"""Punto de entrada y rutas web.py para el catálogo de productos."""

import os

import web

from controllers.product_controller import ProductController
from models.product_repository import SQLiteProductRepository


urls = (
    "/", "Index",
    "/products/add", "AddProduct",
    "/products/search", "SearchProduct",
    "/products/delete", "DeleteProduct",
    "/traversals", "Traversals",
    "/health", "Health",
)

app = web.application(urls, globals())

# Permite configurar la ubicación de la base de datos mediante una variable de entorno.
database_path = os.environ.get("PRODUCTS_DATABASE", "data/products.db")
repository = SQLiteProductRepository(database_path)
controller = ProductController(repository)
render = web.template.render("views/templates/", base="layout")


class Index:
    def GET(self):
        products = controller.list_products()
        return render.index(products, len(controller.tree))


class AddProduct:
    def GET(self):
        return render.add_product(None, None)

    def POST(self):
        data = web.input()
        success, message = controller.add_product(data)
        if success:
            return render.add_product(message, None)
        return render.add_product(None, message, data)


class SearchProduct:
    def GET(self):
        return render.search_product(None, None, "")

    def POST(self):
        data = web.input(code="")
        product = controller.search_product(data.code)
        if product is None:
            return render.search_product(None, "No se encontró un producto con ese código.", data.code)
        return render.search_product(product, None, data.code)


class DeleteProduct:
    def GET(self):
        return render.delete_product(None, None)

    def POST(self):
        data = web.input(code="")
        success, message = controller.delete_product(data.code)
        if success:
            return render.delete_product(message, None)
        return render.delete_product(None, message, data.code)


class Traversals:
    def GET(self):
        return render.traversals(controller.get_traversals())


class Health:
    def GET(self):
        return "OK"


if __name__ == "__main__":
    app.run()
