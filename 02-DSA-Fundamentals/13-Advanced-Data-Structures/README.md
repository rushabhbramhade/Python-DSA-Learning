# 13 — Advanced Data Structures

[← Back to DSA Fundamentals](../README.md)

Tries, union-find and segment trees solve specialised problems faster than the basic structures. Study them after the fundamentals and learn when each one is worth the complexity.

## What you should learn

- Trie: prefix storage and lookup
- Union-find: dynamic connectivity
- Segment tree: range queries and updates
- Fenwick tree: prefix sums with updates
- How to choose an advanced structure

## Key concepts

### Trie (prefix tree)

A trie stores strings character by character. Each node represents a prefix and has children keyed by the next character.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
```

- Insert a word: walk or create one node per character, then mark the end.
- Search a word: walk the characters and check `is_word`.
- Prefix search: walk the prefix; if it exists, at least one word starts with it.

**Cost:** O(L) per operation, where L is the word length. Space is O(total characters). Used in autocomplete, spell checkers and IP routing.

### Union-find (disjoint set)

Union-find tracks a collection of disjoint sets and supports:

- `find(x)` — the representative of x's set
- `union(a, b)` — merge two sets
- `connected(a, b)` — same set?

With path compression and union by rank, operations are nearly O(1) amortised. Used in Kruskal's algorithm, network connectivity and grouping problems.

### Segment tree

A segment tree stores aggregate values (sum, minimum, maximum) over ranges and supports:

- point or range update
- range query

Build is O(n), each query or update is O(log n), and space is O(n) or O(4n) for the array representation. Used for range sums, range minimum queries and interval problems.

### Fenwick tree (binary indexed tree)

A Fenwick tree supports prefix sums and point updates in O(log n) with less code and memory than a segment tree. It cannot handle arbitrary range updates as easily, which is where a segment tree with lazy propagation wins.

### Choosing

| Problem | Structure |
|---------|-----------|
| Prefix lookup, autocomplete | Trie |
| Dynamic connectivity, grouping | Union-find |
| Range query plus updates | Segment tree or Fenwick tree |
| Simple prefix sums without updates | Prefix array |

Do not reach for an advanced structure unless the constraints demand it. A hash map or a prefix array is often enough.

## Complexity

| Structure | Operation | Time | Space |
|-----------|-----------|------|-------|
| Trie | Insert / search | O(L) | O(total characters) |
| Union-find | Find / union | O(α(n)) amortised | O(n) |
| Segment tree | Build | O(n) | O(n) |
| Segment tree | Query / update | O(log n) | O(n) |
| Fenwick tree | Prefix sum / update | O(log n) | O(n) |

`α(n)` is the inverse Ackermann function, which is effectively constant for all realistic inputs.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Using a trie when a hash set of strings is enough.
- Forgetting path compression or union by rank, losing the near-constant performance.
- Using a segment tree for a static array where a prefix sum array is simpler.
- Ignoring the memory cost of O(4n) segment tree arrays.

## Practice

- Implement a trie with `insert`, `search` and `starts_with`.
- Use union-find to count connected components in a graph.
- Implement a range-sum segment tree and test point updates.
- Solve a dynamic connectivity problem with union-find.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Graphs](../12-Graphs/README.md) · [Problem-Solving Patterns →](../../03-DSA-Problem-Solving-Patterns/README.md)
