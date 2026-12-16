"""Intervals: merging, scheduling and counting meeting rooms."""

import heapq


def merge_intervals(intervals):
    """Merge overlapping or touching intervals."""
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda pair: pair[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def can_attend_all(intervals):
    """Return True when no two intervals overlap.

    Touching intervals such as [1, 2] and [2, 3] are allowed.
    """
    intervals = sorted(intervals, key=lambda pair: pair[0])
    for index in range(1, len(intervals)):
        if intervals[index][0] < intervals[index - 1][1]:
            return False
    return True


def min_meeting_rooms(intervals):
    """Return the minimum number of rooms needed."""
    if not intervals:
        return 0
    intervals = sorted(intervals, key=lambda pair: pair[0])
    end_times = []
    for start, end in intervals:
        if end_times and end_times[0] <= start:
            heapq.heappop(end_times)
        heapq.heappush(end_times, end)
    return len(end_times)


print("merged:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
print("attend all:", can_attend_all([[0, 30], [5, 10]]))
print("rooms:", min_meeting_rooms([[0, 30], [5, 10], [15, 20]]))

assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
assert can_attend_all([[1, 2], [2, 3]]) is True
assert can_attend_all([[1, 3], [2, 4]]) is False
assert min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2

# TODO: implement `erase_overlap_intervals(intervals)`.
