"""Implementación encapsulada de un árbol binario de búsqueda de productos."""


class TreeNode:
    """Nodo del árbol. Sus atributos internos no se modifican desde fuera."""

    def __init__(self, product):
        self._product = product
        self._left = None
        self._right = None

    @property
    def product(self):
        return self._product

    @property
    def left(self):
        return self._left

    @property
    def right(self):
        return self._right


class BinarySearchTree:
    """ABB ordenado por el código único del producto."""

    def __init__(self):
        self._root = None
        self._size = 0

    @property
    def size(self):
        return self._size

    def __len__(self):
        return self._size

    @staticmethod
    def _key(code):
        return str(code).strip().upper()

    def insert(self, product):
        """Inserta un producto; devuelve False si el código ya existe."""
        key = self._key(product.code)
        if self._root is None:
            self._root = TreeNode(product)
            self._size = 1
            return True

        current = self._root
        while True:
            current_key = self._key(current.product.code)
            if key == current_key:
                return False
            if key < current_key:
                if current._left is None:
                    current._left = TreeNode(product)
                    self._size += 1
                    return True
                current = current._left
            else:
                if current._right is None:
                    current._right = TreeNode(product)
                    self._size += 1
                    return True
                current = current._right

    def search(self, code):
        """Busca por código y devuelve el producto o None."""
        key = self._key(code)
        current = self._root
        while current is not None:
            current_key = self._key(current.product.code)
            if key == current_key:
                return current.product
            current = current._left if key < current_key else current._right
        return None

    def delete(self, code):
        """Elimina por código (0, 1 o 2 hijos); devuelve True si existía."""
        key = self._key(code)
        self._root, deleted = self._delete_node(self._root, key)
        if deleted:
            self._size -= 1
        return deleted

    def _delete_node(self, node, key):
        if node is None:
            return None, False

        node_key = self._key(node.product.code)
        if key < node_key:
            node._left, deleted = self._delete_node(node._left, key)
            return node, deleted
        if key > node_key:
            node._right, deleted = self._delete_node(node._right, key)
            return node, deleted

        # Caso 1: hoja; caso 2: solamente un hijo.
        if node._left is None:
            return node._right, True
        if node._right is None:
            return node._left, True

        # Caso 3: dos hijos. Se sustituye por el sucesor inorden.
        successor = self._minimum(node._right)
        node._product = successor.product
        node._right, _ = self._delete_node(
            node._right, self._key(successor.product.code)
        )
        return node, True

    @staticmethod
    def _minimum(node):
        while node._left is not None:
            node = node._left
        return node

    def inorder(self):
        """Recorrido inorden: izquierda, raíz, derecha (ordenado por código)."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.product)
                visit(node.right)

        visit(self._root)
        return result

    def preorder(self):
        """Recorrido preorden: raíz, izquierda, derecha."""
        result = []

        def visit(node):
            if node is not None:
                result.append(node.product)
                visit(node.left)
                visit(node.right)

        visit(self._root)
        return result

    def postorder(self):
        """Recorrido postorden: izquierda, derecha, raíz."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                visit(node.right)
                result.append(node.product)

        visit(self._root)
        return result
