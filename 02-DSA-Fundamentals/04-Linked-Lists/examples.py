"""Singly linked list: prepend, append, delete, search and traverse."""


class Node:
    """A single node in a linked list."""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """A minimal singly linked list."""

    def __init__(self):
        self.head = None
        self.size = 0

    def prepend(self, value):
        """Add at the head in O(1)."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self.size += 1

    def append(self, value):
        """Add at the tail in O(n) without a tail pointer."""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    def delete(self, value):
        """Delete the first node with the given value."""
        current = self.head
        previous = None
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self.size -= 1
                return True
            previous = current
            current = current.next
        return False

    def find(self, value):
        """Return the node containing value, or None."""
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def to_list(self):
        """Return the values as a Python list."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __len__(self):
        return self.size


linked = LinkedList()
linked.append(2)
linked.append(3)
linked.prepend(1)
print("list:", linked.to_list())
print("size:", len(linked))

linked.delete(2)
print("after delete:", linked.to_list())
print("find 3:", linked.find(3).value)
print("find 99:", linked.find(99))

assert linked.to_list() == [1, 3]
assert len(linked) == 2
assert linked.delete(99) is False

# TODO: add `reverse()` and `find_middle()` methods with tests.
