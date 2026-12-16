"""Hash tables: frequency counting, two-sum and a tiny hash map."""


class SimpleHashMap:
    """A small chaining hash map for learning, not for production."""

    def __init__(self, buckets=8):
        self.buckets = [[] for _ in range(buckets)]
        self.size = 0

    def _index(self, key):
        return hash(key) % len(self.buckets)

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1

    def get(self, key, default=None):
        bucket = self.buckets[self._index(key)]
        for stored_key, value in bucket:
            if stored_key == key:
                return value
        return default

    def remove(self, key):
        bucket = self.buckets[self._index(key)]
        for index, (stored_key, _) in enumerate(bucket):
            if stored_key == key:
                bucket.pop(index)
                self.size -= 1
                return True
        return False


def frequency(items):
    """Count occurrences in one pass."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def two_sum(numbers, target):
    """Return indices of two numbers that add to target."""
    seen = {}
    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index
    return []


table = SimpleHashMap()
table.put("name", "Rushabh")
table.put("age", 20)
print("name:", table.get("name"))
print("missing:", table.get("email", "not found"))
print("remove age:", table.remove("age"))
print("age after remove:", table.get("age"))

print("frequency:", frequency("banana"))
print("two sum:", two_sum([2, 7, 11, 15], 9))

assert frequency("aab") == {"a": 2, "b": 1}
assert two_sum([3, 2, 4], 6) == [1, 2]
assert table.get("name") == "Rushabh"

# TODO: use a dictionary to find the first duplicate in a list.
