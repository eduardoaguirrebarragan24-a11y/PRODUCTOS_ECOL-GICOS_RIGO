import unittest

from models.binary_search_tree import BinarySearchTree
from models.product import Product


def make_product(code):
    return Product.create(code, "Producto " + code, "Accesorio", "Marca", 100, 5)


class BinarySearchTreeTests(unittest.TestCase):
    def setUp(self):
        self.tree = BinarySearchTree()
        for code in ("M", "C", "T", "A", "E", "R", "Z"):
            self.tree.insert(make_product(code))

    def test_insert_and_duplicate(self):
        self.assertEqual(len(self.tree), 7)
        self.assertFalse(self.tree.insert(make_product("C")))
        self.assertEqual(len(self.tree), 7)

    def test_search_case_insensitive(self):
        self.assertEqual(self.tree.search("c").code, "C")
        self.assertIsNone(self.tree.search("NO-EXISTE"))

    def test_inorder(self):
        self.assertEqual(
            [p.code for p in self.tree.inorder()],
            ["A", "C", "E", "M", "R", "T", "Z"],
        )

    def test_delete_leaf_one_child_and_two_children(self):
        # Hoja: A
        self.assertTrue(self.tree.delete("A"))
        # Un hijo: C ahora solamente conserva a E.
        self.assertTrue(self.tree.delete("C"))
        # Dos hijos: M tiene a E y T como subárboles.
        self.assertTrue(self.tree.delete("M"))
        self.assertFalse(self.tree.delete("M"))
        self.assertEqual(
            [p.code for p in self.tree.inorder()], ["E", "R", "T", "Z"]
        )
        self.assertEqual(len(self.tree), 4)

    def test_empty_tree(self):
        tree = BinarySearchTree()
        self.assertEqual(tree.inorder(), [])
        self.assertIsNone(tree.search("X"))
        self.assertFalse(tree.delete("X"))


if __name__ == "__main__":
    unittest.main()
