"""Binary search tree: insert, search, traversal and minimum."""


class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert a value iteratively."""
        if self.root is None:
            self.root = BSTNode(value)
            return
        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = BSTNode(value)
                    return
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = BSTNode(value)
                    return
                current = current.right
            else:
                return   # duplicates are ignored

    def search(self, value):
        """Return True when value is in the tree."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def inorder(self, node=None, result=None):
        """Return values in sorted order."""
        if node is None and result is None:
            node, result = self.root, []
        if result is None:
            result = []
        if node is None:
            return result
        self.inorder(node.left, result)
        result.append(node.value)
        self.inorder(node.right, result)
        return result

    def minimum(self):
        """Return the smallest value."""
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.value

    def height(self):
        """Return the height of the tree, with -1 for an empty tree."""

        def _height(node):
            if node is None:
                return -1
            return 1 + max(_height(node.left), _height(node.right))

        return _height(self.root)


tree = BST()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    tree.insert(value)

print("inorder:", tree.inorder())
print("search 7:", tree.search(7))
print("search 99:", tree.search(99))
print("minimum:", tree.minimum())
print("height:", tree.height())

assert tree.inorder() == [1, 3, 4, 6, 7, 8, 10, 13, 14]
assert tree.search(13) is True
assert tree.search(2) is False
assert tree.minimum() == 1

# TODO: implement `delete(value)` for the three deletion cases.
