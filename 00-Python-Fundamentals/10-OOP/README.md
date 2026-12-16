# 10 — Object-Oriented Programming

[← Back to Python Fundamentals](../README.md)

Object-oriented programming groups data and the operations on that data into classes. It helps model real concepts and keeps large programs organised.

## What you should learn

- Classes, objects and `__init__`
- Instance attributes and methods
- Encapsulation and naming conventions
- Inheritance and `super()`
- `__str__` and `__repr__`

## Key concepts

### A class and an object

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof"

dog = Dog("Rex", 3)
print(dog.bark())
```

`__init__` runs when an object is created. `self` refers to the current object.

### Class vs instance attributes

```python
class Counter:
    count = 0          # shared by all instances

    def __init__(self):
        self.value = 0 # unique per instance
```

Avoid mutable class attributes unless sharing is intentional.

### Encapsulation

Python has no true private fields. A leading underscore (`self._balance`) signals "internal, do not touch". Two underscores trigger name mangling, which is rarely needed.

### Inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):
        return "meow"
```

`super().__init__(name)` calls the parent constructor. Prefer composition when the relationship is not genuinely "is a".

### Readable objects

```python
def __str__(self):
    return f"Dog({self.name})"

def __repr__(self):
    return f"Dog(name={self.name!r}, age={self.age!r})"
```

`str()` is for users; `repr()` is for developers and debugging.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting `self` as the first parameter of a method.
- Using a mutable class attribute when each object needs its own copy.
- Building deep inheritance trees for simple code reuse.
- Printing inside methods instead of returning values.

## Practice

- Create a `Rectangle` class with area and perimeter methods.
- Add a `__str__` method to the class.
- Create a `SavingsAccount` subclass with a monthly interest method.
- Write three asserts that check the class behaviour.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Functions](../09-Functions/README.md) · [File Handling →](../11-File-Handling/README.md)
