"""Tree traversal: DFS orders, BFS levels, depth and inversion."""

from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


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
    """Return values grouped by level."""
    if node is None:
        return []
    levels = []
    queue = deque([node])
    while queue:
        level = []
        for _ in range(len(queue)):
            current = queue.popleft()
            level.append(current.value)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        levels.append(level)
    return levels


def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))


def invert(node):
    """Mirror the tree in place and return its root."""
    if node is None:
        return None
    node.left, node.right = invert(node.right), invert(node.left)
    return node


#        1
#       / \
#      2   3
#     / \   \
#    4   5   6
root = TreeNode(1)
root.left = TreeNode(2, TreeNode(4), TreeNode(5))
root.right = TreeNode(3, None, TreeNode(6))

print("preorder:", preorder(root))
print("inorder:", inorder(root))
print("postorder:", postorder(root))
print("levels:", level_order(root))
print("depth:", max_depth(root))

invert(root)
print("inverted levels:", level_order(root))

assert preorder(root) == [1, 3, 6, 2, 5, 4]
assert inorder(root) == [6, 3, 1, 5, 2, 4]
assert postorder(root) == [6, 3, 5, 4, 2, 1]
assert level_order(root) == [[1], [3, 2], [6, 5, 4]]
assert max_depth(root) == 3

# TODO: implement iterative inorder traversal with an explicit stack.
