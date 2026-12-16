"""Binary tree: traversals, height and node count."""

from collections import deque


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def preorder(node, result=None):
    if result is None:
        result = []
    if node is None:
        return result
    result.append(node.value)
    preorder(node.left, result)
    preorder(node.right, result)
    return result


def inorder(node, result=None):
    if result is None:
        result = []
    if node is None:
        return result
    inorder(node.left, result)
    result.append(node.value)
    inorder(node.right, result)
    return result


def postorder(node, result=None):
    if result is None:
        result = []
    if node is None:
        return result
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.value)
    return result


def level_order(node):
    """Breadth-first traversal using a queue."""
    if node is None:
        return []
    values = []
    queue = deque([node])
    while queue:
        current = queue.popleft()
        values.append(current.value)
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return values


def height(node):
    """Return the height, with -1 for an empty tree."""
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))


def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


#        1
#       / \
#      2   3
#     / \   \
#    4   5   6
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

print("preorder:", preorder(root))
print("inorder:", inorder(root))
print("postorder:", postorder(root))
print("level order:", level_order(root))
print("height:", height(root))
print("nodes:", count_nodes(root))

assert preorder(root) == [1, 2, 4, 5, 3, 6]
assert inorder(root) == [4, 2, 5, 1, 3, 6]
assert postorder(root) == [4, 5, 2, 6, 3, 1]
assert level_order(root) == [1, 2, 3, 4, 5, 6]
assert height(root) == 2

# TODO: write `max_value(root)` and `count_leaves(root)`.
