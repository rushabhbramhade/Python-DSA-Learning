# 09 — Trees

[← Back to DSA Fundamentals](../README.md)

A tree is a hierarchical structure of nodes with one root and no cycles. Binary trees are the foundation for search trees, heaps, expression trees and many interview problems.

## What you should learn

- Root, parent, child, leaf, height and depth
- Building a binary tree node
- Preorder, inorder, postorder and level-order traversal
- Recursive and iterative traversal
- Calculating height and counting nodes

## Key concepts

### Terminology

- **Root:** the top node, with no parent.
- **Leaf:** a node with no children.
- **Height:** the number of edges on the longest path from a node to a leaf.
- **Depth:** the number of edges from the root to a node.
- **Subtree:** a node together with all its descendants.

### A binary tree node

```python
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
```

A binary tree allows at most two children per node.

### Depth-first traversals

```python
def preorder(node):
    if node is None:
        return
    print(node.value)     # root
    preorder(node.left)
    preorder(node.right)

def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.value)     # root
    inorder(node.right)

def postorder(node):
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.value)     # root
```

- **Preorder:** copy a tree, serialise it.
- **Inorder:** visit a BST in sorted order.
- **Postorder:** delete a tree, evaluate an expression tree.

### Level-order traversal

Use a queue. Visit every node at depth 0, then depth 1, and so on.

```python
from collections import deque

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result
```

### Height and node count

```python
def height(node):
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))
```

The empty tree has height -1 by this convention; some books use 0 for a single node. Be consistent.

### Recursion is natural here

Each child is the root of a smaller tree, so the same function applies. The recursion depth equals the height of the tree.

## Complexity

| Operation | Time | Space |
|-----------|------|-------|
| Traverse all nodes | O(n) | O(h) recursion stack |
| Level-order traversal | O(n) | O(w) queue, w is max width |
| Height | O(n) | O(h) |
| Count nodes | O(n) | O(h) |
| Search in a general binary tree | O(n) | O(h) |

`n` is the number of nodes and `h` is the height. In a balanced tree `h = O(log n)`; in a skewed tree `h = O(n)`.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting the `None` base case, causing an AttributeError.
- Confusing height (edges) with the number of levels (nodes).
- Using DFS recursion on a very deep tree and hitting the recursion limit.
- Assuming every binary tree is a binary search tree.

## Practice

- Find the maximum value in a binary tree.
- Count the leaf nodes.
- Check whether two trees are identical.
- Print a tree level by level with each level on its own line.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Recursion](../08-Recursion/README.md) · [Binary Search Trees →](../10-Binary-Search-Trees/README.md)
