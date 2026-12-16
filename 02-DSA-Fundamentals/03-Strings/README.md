# 03 — Strings

[← Back to DSA Fundamentals](../README.md)

A string is an immutable sequence of characters. Immutability makes strings safe to share, but every modification creates a new string, which affects complexity.

## What you should learn

- Indexing, slicing and iteration
- Why string concatenation in a loop is slow
- The difference between `split()` and `join()`
- Character codes with `ord()` and `chr()`
- Common interview operations: palindrome, anagram, frequency

## Key concepts

### Strings are sequences

```python
text = "algorithm"
print(text[0])        # a
print(text[-1])       # m
print(text[1:4])      # lgo
print(len(text))      # 9
```

### Immutability

```python
text = "cat"
# text[0] = "b"      # TypeError
text = "b" + text[1:]
```

Every change builds a new string. In a loop, repeated concatenation copies the growing string each time, leading to O(n²) work.

```python
# Slow for many pieces
result = ""
for word in words:
    result += word

# Fast: join allocates once
result = "".join(words)
```

### Common operations

```python
"a,b,c".split(",")          # ["a", "b", "c"]
"-".join(["a", "b"])        # "a-b"
" Hello ".strip()           # "Hello"
"abc".upper()               # "ABC"
"abc".find("b")             # 1
"abc".count("a")            # 1
```

### Character codes

```python
ord("A")    # 65
chr(97)     # "a"
```

Codes are useful for frequency arrays and simple ciphers. For letters, ensure the input is normalised first.

### Frequency counting

A dictionary or a fixed-size list of 26 counters both work. The list is O(1) extra space for lowercase English letters, while the dictionary adapts to any character set.

### Palindrome check

Compare characters from both ends. This is the two-pointers pattern in its simplest form.

### Anagram check

Two strings are anagrams when they have the same character counts. Sorting is O(n log n); counting is O(n).

## Complexity

| Operation | Time | Why |
|-----------|------|-----|
| Index/slice one character | O(1) | Direct access |
| Slice k characters | O(k) | Creates a new string |
| Concatenate two strings | O(n + m) | Copies both |
| Concatenate in a loop | O(n²) | Copies the growing result each time |
| `join` k pieces | O(total length) | Allocates once |
| Search a substring | O(n * m) worst | Naive matching |
| Sort characters | O(n log n) | Comparison sort |
| Frequency count | O(n) time, O(k) space | One pass, k distinct characters |

Use `"".join(parts)` when building a string from many pieces.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Building a string with `+=` inside a large loop.
- Forgetting that slicing copies the string.
- Ignoring case, spaces or punctuation in palindrome checks.
- Assuming `find()` raises an error when the substring is missing; it returns -1.

## Practice

- Find the first non-repeating character in a string.
- Check whether two strings are one edit away from each other.
- Compress a string using counts, for example `aabccc` becomes `a2b1c3`.
- Implement `atoi`-style conversion with validation.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Arrays](../02-Arrays/README.md) · [Linked Lists →](../04-Linked-Lists/README.md)
