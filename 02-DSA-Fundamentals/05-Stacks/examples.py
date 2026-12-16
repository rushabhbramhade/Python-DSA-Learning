"""Stack: LIFO operations and balanced parentheses."""


class Stack:
    """A small stack built on a Python list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from an empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


def is_balanced(text):
    """Return True when brackets are correctly matched."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


stack = Stack()
stack.push("a")
stack.push("b")
print("peek:", stack.peek())
print("pop:", stack.pop())
print("size:", len(stack))

print("balanced:", is_balanced("([]{})"))
print("not balanced:", is_balanced("([)]"))

assert is_balanced("()") is True
assert is_balanced("(]") is False
assert stack.is_empty() is False

# TODO: evaluate a postfix expression such as "3 4 + 2 *" using a stack.
