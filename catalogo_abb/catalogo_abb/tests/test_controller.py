import tempfile
import unittest
from pathlib import Path

from controllers.product_controller import ProductController
from models.product_repository import SQLiteProductRepository


class ProductControllerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        database = Path(self.temp_dir.name) / "test.db"
        self.repository = SQLiteProductRepository(database)
        self.controller = ProductController(self.repository)

    def tearDown(self):
        self.temp_dir.cleanup()

    def sample(self, code="TEC-01"):
        return {
            "code": code,
            "name": "Teclado reciclado",
            "category": "Teclado",
            "brand": "EcoTech",
            "price": "599.90",
            "stock": "10",
            "eco_description": "Plástico reciclado",
        }

    def test_add_search_and_persistence(self):
        ok, message = self.controller.add_product(self.sample())
        self.assertTrue(ok, message)
        self.assertEqual(self.controller.search_product("tec-01").name, "Teclado reciclado")
        # Nueva instancia: reconstrucción del árbol desde SQLite.
        reloaded = ProductController(self.repository)
        self.assertEqual(len(reloaded.tree), 1)
        self.assertEqual(reloaded.search_product("TEC-01").stock, 10)

    def test_reject_duplicate_and_invalid_product(self):
        self.assertTrue(self.controller.add_product(self.sample())[0])
        self.assertFalse(self.controller.add_product(self.sample())[0])
        invalid = self.sample("TEC-02")
        invalid["price"] = "-5"
        self.assertFalse(self.controller.add_product(invalid)[0])
        self.assertEqual(len(self.controller.tree), 1)

    def test_delete_updates_database_and_tree(self):
        self.controller.add_product(self.sample())
        self.assertTrue(self.controller.delete_product("TEC-01")[0])
        self.assertIsNone(self.controller.search_product("TEC-01"))
        self.assertIsNone(self.repository.find("TEC-01"))
        self.assertEqual(len(self.controller.tree), 0)

    def test_all_traversals_contain_products(self):
        for code in ("M", "A", "Z"):
            self.controller.add_product(self.sample(code))
        traversals = self.controller.get_traversals()
        self.assertEqual([p.code for p in traversals["inorder"]], ["A", "M", "Z"])
        self.assertEqual(len(traversals["preorder"]), 3)
        self.assertEqual(len(traversals["postorder"]), 3)


if __name__ == "__main__":
    unittest.main()
