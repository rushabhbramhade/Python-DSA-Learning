"""Strings: indexing, slicing, methods and f-strings."""

text = "Python programming"

print("first character:", text[0])
print("last character:", text[-1])
print("first six:", text[:6])
print("reversed:", text[::-1])
print("length:", len(text))

print("lower:", text.lower())
print("upper:", text.upper())
print("words:", text.split())
print("hyphenated:", "-".join(text.split()))

sentence = "  Learning Python is fun  "
clean = sentence.strip()
print("clean:", repr(clean))
print("starts with Learning:", clean.startswith("Learning"))
print("count of 'n':", clean.count("n"))

name = "Rushabh"
score = 91.5
print(f"{name} scored {score:.1f}%")

# Strings are immutable: this creates a new string.
changed = "b" + "cat"[1:]
print("changed:", changed)

# TODO: count the vowels in `clean` using a loop.
