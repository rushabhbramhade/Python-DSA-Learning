"""Heap and top-k: kth largest, frequent words and closest points."""

import heapq
from collections import Counter


def kth_largest(numbers, k):
    """Return the k-th largest value using a size-k min-heap."""
    if k <= 0:
        raise ValueError("k must be positive")
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def top_k_frequent(words, k):
    """Return the k most frequent words, ties broken alphabetically."""
    counts = Counter(words)
    heap = []
    for word, count in counts.items():
        heapq.heappush(heap, (count, word))
        if len(heap) > k:
            heapq.heappop(heap)
    return [word for count, word in sorted(heap, key=lambda pair: (-pair[0], pair[1]))]


def k_closest(points, k):
    """Return the k points closest to the origin."""
    heap = []
    for x, y in points:
        distance = x * x + y * y
        heapq.heappush(heap, (-distance, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted([[x, y] for _, x, y in heap])


print("3rd largest:", kth_largest([3, 2, 1, 5, 6, 4], 3))
print("top words:", top_k_frequent(["a", "b", "a", "c", "b", "a"], 2))
print("closest:", k_closest([[1, 3], [-2, 2], [2, -2]], 2))

assert kth_largest([3, 2, 1, 5, 6, 4], 3) == 4
assert top_k_frequent(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]
assert k_closest([[1, 3], [-2, 2], [2, -2]], 2) == [[-2, 2], [2, -2]]

# TODO: maintain the running median with a max-heap and a min-heap.
