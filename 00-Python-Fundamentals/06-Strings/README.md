# 06 — Strings

[← Back to Python Fundamentals](../README.md)

Strings are immutable sequences of characters. Python provides slicing and a rich set of methods for cleaning, searching and formatting text.

## What you should learn

- Indexing and slicing
- Common string methods
- f-strings and formatting
- Immutability and why it matters
- Iterating over characters

## Key concepts

### Indexing and slicing

```python
text = "Python"
text[0]      # 'P'
text[-1]     # 'n'
text[1:4]    # 'yth'  (start included, end excluded)
text[:3]     # 'Pyt'
text[3:]     # 'hon'
text[::-1]   # 'nohtyP'
```

### Common methods

```python
"  Hello  ".strip()          # "Hello"
"Hello".lower()              # "hello"
"Hello".upper()              # "HELLO"
"a,b,c".split(",")           # ["a", "b", "c"]
"-".join(["a", "b"])         # "a-b"
"hello".replace("l", "L")    # "heLLo"
"hello".find("l")            # 2
"hello".count("l")           # 2
"hello".startswith("he")     # True
```

Methods return new strings; they never modify the original.

### f-strings

```python
name = "Rushabh"
score = 91.5
print(f"{name} scored {score:.1f}")
```

The `:.1f` formats a float with one decimal place.

### Immutability

```python
text = "cat"
# text[0] = "b"   # TypeError
text = "b" + text[1:]   # create a new string
```

Immutability makes strings safe to share, but repeated concatenation in a loop is slow. Collect pieces in a list and `"".join(parts)` instead.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Trying to assign to a character: `text[0] = "x"`.
- Confusing `find()` (returns -1) with `index()` (raises an error).
- Forgetting that slicing excludes the end index.
- Building a large string with `+=` inside a loop.

## Practice

- Reverse a string using slicing.
- Count the vowels in a sentence.
- Clean extra spaces and capitalise each word in a name.
- Check whether a string is a palindrome, ignoring case and spaces.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Loops](../05-Loops/README.md) · [Lists, Tuples and Sets →](../07-Lists-Tuples-Sets/README.md)
