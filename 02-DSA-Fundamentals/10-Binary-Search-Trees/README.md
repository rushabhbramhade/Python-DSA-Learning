# 10 — Binary Search Trees

[← Back to DSA Fundamentals](../README.md)

A binary search tree keeps the left subtree smaller than the node and the right subtree larger. This ordering makes search, insertion and deletion fast when the tree is balanced.

## What you should learn

- The BST property
- Search and insertion
- Inorder traversal produces sorted order
- Deletion cases
- Balanced versus skewed trees

## Key concepts

### The property

For every node:

- all values in the left subtree are smaller,
- all values in the right subtree are larger.

This must hold for the entire subtree, not only the immediate children.

### Search

```python
def search(node, target):
    if node is None:
        return None
    if target == node.value:
        return node
    if target < node.value:
        return search(node.left, target)
    return search(node.right, target)
```

Each comparison discards one side of the tree. The cost is O(h), where `h` is the height.

### Insert

Walk down like search and attach the new node at the empty spot. Duplicates can be rejected or stored with a count.

### Inorder traversal

Inorder visits left, node, right, which produces values in sorted order. This is the easiest way to verify a BST.

### Deletion

Three cases:

1. **Leaf:** remove it.
2. **One child:** replace the node with its child.
3. **Two children:** replace the value with the inorder successor (smallest value in the right subtree), then delete that successor.

### Balanced versus skewed

A balanced BST has height O(log n). Inserting sorted data into a naive BST creates a chain with height O(n), and every operation becomes linear. Self-balancing trees such as AVL and red-black trees fix this; Python's standard library does not include one.

### BST versus hash table

A hash table gives faster average lookup, but a BST keeps order, supports range queries and finds the minimum or maximum efficiently.

## Complexity

| Operation | Balanced | Skewed |
|-----------|----------|--------|
| Search | O(log n) | O(n) |
| Insert | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Find min/max | O(log n) | O(n) |
| Inorder traversal | O(n) | O(n) |
| Space | O(n) | O(n) |

The height determines the cost. A balanced tree is the difference between O(log n) and O(n).

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Checking only immediate children instead of the whole subtree property.
- Forgetting that inserting sorted data creates a skewed tree.
- Using a BST when a plain dictionary is faster and order is not needed.
- Losing the root reference during deletion.

## Practice

- Validate whether a given binary tree is a BST.
- Find the k-th smallest element using inorder traversal.
- Delete a node with two children.
- Compare search time in a balanced and a skewed BST.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Trees](../09-Trees/README.md) · [Heaps →](../11-Heaps/README.md)
