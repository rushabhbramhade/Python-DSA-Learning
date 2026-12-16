"""Stack patterns: balanced brackets, min-stack and postfix evaluation."""

import operator


def is_valid_brackets(text):
    """Return True when every opening bracket has a matching closing one."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


class MinStack:
    """A stack that returns its minimum in O(1)."""

    def __init__(self):
        self._items = []
        self._minimums = []

    def push(self, value):
        self._items.append(value)
        if not self._minimums or value <= self._minimums[-1]:
            self._minimums.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("pop from an empty stack")
        value = self._items.pop()
        if value == self._minimums[-1]:
            self._minimums.pop()
        return value

    def top(self):
        return self._items[-1]

    def get_min(self):
        return self._minimums[-1]


def evaluate_rpn(tokens):
    """Evaluate a postfix expression such as ['3', '4', '+', '2', '*']."""
    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.floordiv,
    }
    stack = []
    for token in tokens:
        if token in operations:
            right = stack.pop()
            left = stack.pop()
            stack.append(operations[token](left, right))
        else:
            stack.append(int(token))
    return stack[0]


print("brackets:", is_valid_brackets("([]{})"))
print("invalid:", is_valid_brackets("([)]"))

stack = MinStack()
stack.push(5)
stack.push(2)
stack.push(7)
print("min:", stack.get_min())
print("pop:", stack.pop())
print("min after pop:", stack.get_min())

print("rpn:", evaluate_rpn(["3", "4", "+", "2", "*"]))

assert is_valid_brackets("()[]{}") is True
assert is_valid_brackets("(]") is False
assert stack.get_min() == 2
assert evaluate_rpn(["3", "4", "+", "2", "*"]) == 14

# TODO: decode a nested string such as "3[a2[c]]" using a stack.
