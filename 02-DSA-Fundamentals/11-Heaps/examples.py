"""Heaps: heapq, top-k values and a simple priority queue."""

import heapq


def k_largest(numbers, k):
    """Return the k largest values using a min-heap of size k."""
    if k <= 0:
        return []
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(heap, reverse=True)


def k_smallest(numbers, k):
    """Return the k smallest values."""
    return heapq.nsmallest(k, numbers)


def merge_sorted(lists):
    """Merge sorted lists using a heap."""
    return list(heapq.merge(*lists))


numbers = [5, 1, 9, 3, 7, 2, 8]

heap = numbers.copy()
heapq.heapify(heap)
print("min:", heap[0])
print("pop:", heapq.heappop(heap))

print("3 largest:", k_largest(numbers, 3))
print("3 smallest:", k_smallest(numbers, 3))
print("merged:", merge_sorted([[1, 4], [2, 5], [3, 6]]))

# Max-heap with negated values.
max_heap = []
for number in [4, 10, 3]:
    heapq.heappush(max_heap, -number)
print("max:", -max_heap[0])

assert k_largest(numbers, 3) == [9, 8, 7]
assert k_smallest(numbers, 3) == [1, 2, 3]
assert heap[0] == 2   # 1 was popped

# TODO: use two heaps to maintain the running median of a stream.
