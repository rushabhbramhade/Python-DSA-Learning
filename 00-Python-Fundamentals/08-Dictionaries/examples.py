"""Dictionaries: key-value storage and frequency counting."""

student = {"name": "Ana", "age": 21, "score": 90}
print("name:", student["name"])
print("email:", student.get("email", "not provided"))

student["email"] = "ana@example.com"
student["age"] = 22
print("updated:", student)

# Iteration
for key, value in student.items():
    print(key, "=", value)

# Frequency counting
sentence = "the cat and the dog and the bird"
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
print("counts:", counts)

# Nested dictionaries
users = {
    "ana": {"age": 21, "active": True},
    "bo": {"age": 19, "active": False},
}
for name, info in users.items():
    status = "active" if info["active"] else "inactive"
    print(name, "is", status)

# TODO: find the word with the highest count without using max() on values directly.
