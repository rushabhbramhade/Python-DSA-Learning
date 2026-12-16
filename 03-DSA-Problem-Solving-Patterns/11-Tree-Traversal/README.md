# 11 — Tree Traversal

[← Back to Patterns](../README.md)

Visit every node in a deliberate order: depth-first for structure, breadth-first for levels.

## Definition

Tree traversal is the order in which nodes are visited. Depth-first traversal goes down a branch before backtracking and splits into preorder, inorder and postorder. Breadth-first traversal visits nodes level by level using a queue.

## Working principle

1. Choose the order based on what the problem needs.
2. For DFS, write a recursive function with a None base case and recurse left and right.
3. For BFS, use a queue and process nodes level by level.
4. Process the node before, between or after the recursive calls.
5. Return or accumulate the result.

## When to use it

- You need to compute a property of every node.
- You need sorted output from a binary search tree.
- You need level-by-level output or the width of a tree.
- You need the depth, diameter or a root-to-leaf path.
- You need to serialise, copy or invert a tree.

## How to recognize the pattern

- The input is a binary tree or a tree node.
- The words `level order`, `depth`, `height`, `path` or `ancestor` appear.
- The problem asks for values grouped by level.
- A BST is involved and sorted order is needed.
- The answer requires visiting every node once.

## Common variations

- **Preorder:** root, left, right. Used for copying and serialising.
- **Inorder:** left, root, right. Produces sorted values for a BST.
- **Postorder:** left, right, root. Used for deletion and bottom-up values.
- **Level order:** BFS with a queue, often grouping each level.
- **Iterative DFS:** use an explicit stack to avoid recursion limits.

## Python implementation example

```python
def inorder(node, result=None):
    if result is None:
        result = []
    if node is None:
        return result
    inorder(node.left, result)
    result.append(node.value)
    inorder(node.right, result)
    return result
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** time because every node is visited once. DFS uses **O(h)** stack space, where h is the tree height; the worst case is O(n) for a skewed tree. BFS uses **O(w)** queue space, where w is the maximum width; the worst case is O(n).

## Common mistakes

- Forgetting the None base case.
- Using the wrong position for processing the node, which changes the order.
- Confusing height (edges) with depth or number of levels.
- Using `list.pop(0)` as the BFS queue.
- Recursing on a very deep tree and hitting Python's recursion limit.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Maximum Depth of Binary Tree
- Invert Binary Tree
- Binary Tree Level Order Traversal
- Validate Binary Search Tree
- Diameter of Binary Tree
- Lowest Common Ancestor of a Binary Tree
- Path Sum
- Binary Tree Zigzag Level Order Traversal

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Recursion and Backtracking](../10-Recursion-and-Backtracking/README.md) · [BFS and DFS →](../12-BFS-and-DFS/README.md)
