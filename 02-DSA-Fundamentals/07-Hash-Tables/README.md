# 07 — Hash Tables

[← Back to DSA Fundamentals](../README.md)

A hash table maps a key to a value by computing a hash of the key and using it as an index into buckets. It gives average O(1) lookup, insertion and deletion.

## What you should learn

- Keys, hashes, buckets and collisions
- Chaining and open addressing
- Load factor and resizing
- Python's `dict` and `set`
- Average versus worst-case complexity

## Key concepts

### The idea

1. Compute `hash(key)`.
2. Map the hash to an index: `index = hash(key) % number_of_buckets`.
3. Store the key-value pair in that bucket.
4. On lookup, repeat the process and compare the key.

### Collisions

Two different keys can map to the same bucket. This is a collision, not a bug.

**Chaining** stores a small list in each bucket. Lookup scans that list.

**Open addressing** probes other slots until it finds an empty one or the key.

### Load factor

`load factor = items / buckets`. As it rises, collisions increase. A good implementation resizes when the load factor passes a threshold (often around 0.66 to 0.75), which keeps operations fast.

### Python dict and set

```python
ages = {"ana": 21, "bo": 19}
ages["cy"] = 22
print(ages["ana"])
print("bo" in ages)       # O(1) average

seen = set()
seen.add(3)
print(3 in seen)          # O(1) average
```

Both use hash tables. `dict` stores key-value pairs; `set` stores only keys.

### Hashable keys

A key must have a stable hash and support equality. Strings, numbers, tuples of hashable values and frozen sets are hashable. Lists and dictionaries are not.

### Average versus worst case

With a good hash function and a bounded load factor, operations are O(1) on average. If every key collides, the table degrades to a linear scan: O(n). Python's implementation is heavily optimised and protects against common collision attacks.

### When to use a hash table

- Counting frequencies
- Checking membership
- Mapping identifiers to records
- Caching results
- Finding pairs that sum to a target

## Complexity

| Operation | Average | Worst |
|-----------|---------|-------|
| Insert | O(1) | O(n) |
| Lookup | O(1) | O(n) |
| Delete | O(1) | O(n) |
| Space | O(n) | O(n) |

The worst case happens when all keys collide. Resizing keeps the load factor low, so the average case dominates in practice.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Using a list as a dictionary key; it is unhashable.
- Forgetting that dictionaries preserve insertion order, not sorted order.
- Assuming O(1) is guaranteed; it is average-case.
- Writing a custom hash map for production when `dict` already exists.

## Practice

- Find the first duplicate in a list.
- Group words by their sorted letters (anagram groups).
- Find the longest consecutive sequence in an unsorted list.
- Implement a cache that stores the last k lookups.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Queues](../06-Queues/README.md) · [Recursion →](../08-Recursion/README.md)
