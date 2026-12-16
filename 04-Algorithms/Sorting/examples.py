"""Sorting: bubble, selection, insertion, merge and quick sort."""


def bubble_sort(items):
    """Sort in place with an early exit when no swaps are needed."""
    result = items.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(items):
    result = items.copy()
    for start in range(len(result)):
        smallest = start
        for index in range(start + 1, len(result)):
            if result[index] < result[smallest]:
                smallest = index
        result[start], result[smallest] = result[smallest], result[start]
    return result


def insertion_sort(items):
    result = items.copy()
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def merge_sort(items):
    if len(items) <= 1:
        return items.copy()
    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items):
    """Simple out-of-place quicksort for learning."""
    if len(items) <= 1:
        return items.copy()
    pivot = items[len(items) // 2]
    smaller = [item for item in items if item < pivot]
    equal = [item for item in items if item == pivot]
    larger = [item for item in items if item > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


sample = [5, 2, 9, 1, 5, 6]
print("bubble:", bubble_sort(sample))
print("selection:", selection_sort(sample))
print("insertion:", insertion_sort(sample))
print("merge:", merge_sort(sample))
print("quick:", quick_sort(sample))
print("built-in:", sorted(sample))

for algorithm in (bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort):
    assert algorithm([3, 1, 2]) == [1, 2, 3]
    assert algorithm([]) == []
    assert algorithm([2, 2, 1]) == [1, 2, 2]

assert sample == [5, 2, 9, 1, 5, 6]   # the input was not modified

# TODO: implement an in-place quicksort with Lomuto partition.
