# 05 — Hashing

[← Back to Patterns](../README.md)

Trade memory for speed: remember seen values and counts in a dictionary or set for average O(1) lookup.

## Definition

Hashing maps keys to values through a hash function. In problem solving, the pattern means using a hash map or hash set to remember information seen so far, so a later lookup avoids a nested scan. Python's `dict` and `set` implement this structure.

## Working principle

1. Choose what to store: a count, the last index, a group key, or just presence.
2. Iterate through the input once.
3. Before inserting the current item, query the map for the information you need.
4. Update the map with the current item.
5. Return or update the answer.

## When to use it

- You need to count frequencies.
- You need to check whether a value has appeared before.
- You need to find a complement, such as `target - current`.
- You need to group items by a derived key.
- You need to cache a result for repeated lookups.

## How to recognize the pattern

- The words `duplicate`, `frequency`, `count`, `pair` or `group` appear.
- A nested loop is used only to search for a previous value.
- The order of the input does not matter for the answer.
- The problem asks for the first unique element or the most frequent k items.
- A prefix sum needs a fast lookup of earlier sums.

## Common variations

- **Frequency map:** value -> count, used for anagrams and top-k.
- **Seen set:** presence only, used for duplicates and cycles.
- **Value -> index map:** used by two-sum to return positions.
- **Grouping key:** sorted string, character count tuple, or a custom signature.
- **Prefix map:** prefix sum or XOR -> earliest index or count.

## Python implementation example

```python
def two_sum(numbers, target):
    seen = {}
    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index
    return []
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** average time for one pass, and **O(n)** space for the map. Lookup, insert and delete are O(1) on average and O(n) in the worst case when all keys collide. Python's dictionaries are heavily optimised, so the average case is what matters in practice.

## Common mistakes

- Using a list for membership checks, turning O(1) into O(n).
- Using an unhashable key such as a list; convert it to a tuple.
- Forgetting to handle duplicate keys or update counts correctly.
- Assuming dictionary order is sorted; it is insertion order.
- Ignoring the O(n) extra space cost in the complexity analysis.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Two Sum
- Contains Duplicate
- Valid Anagram
- Group Anagrams
- Top K Frequent Elements
- Longest Consecutive Sequence
- First Unique Character in a String
- Subarray Sum Equals K

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Prefix Sum](../04-Prefix-Sum/README.md) · [Binary Search →](../06-Binary-Search/README.md)
