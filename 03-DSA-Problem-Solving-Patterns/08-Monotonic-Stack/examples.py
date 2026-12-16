"""Monotonic stack: next greater, daily temperatures, histogram."""


def next_greater(numbers):
    """Return the next greater value for each position, or -1."""
    result = [-1] * len(numbers)
    stack = []                       # indices with decreasing values
    for index, number in enumerate(numbers):
        while stack and numbers[stack[-1]] < number:
            previous = stack.pop()
            result[previous] = number
        stack.append(index)
    return result


def daily_temperatures(temperatures):
    """Return how many days until a warmer temperature for each day."""
    result = [0] * len(temperatures)
    stack = []
    for index, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            result[previous] = index - previous
        stack.append(index)
    return result


def largest_rectangle(heights):
    """Return the area of the largest rectangle in a histogram."""
    stack = []
    best = 0
    for index, height in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > height:
            bar_height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            width = index - left - 1
            best = max(best, bar_height * width)
        stack.append(index)
    return best


print("next greater:", next_greater([2, 1, 2, 4, 3]))
print("days until warmer:", daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
print("largest rectangle:", largest_rectangle([2, 1, 5, 6, 2, 3]))

assert next_greater([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
assert largest_rectangle([2, 1, 5, 6, 2, 3]) == 10

# TODO: implement `next_smaller(numbers)` with an increasing stack.
