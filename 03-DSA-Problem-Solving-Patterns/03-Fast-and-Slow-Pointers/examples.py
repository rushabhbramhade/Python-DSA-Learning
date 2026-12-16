"""Fast and slow pointers: cycles, middle nodes and happy numbers."""


class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def has_cycle(head):
    """Return True when the linked list contains a cycle."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def find_middle(head):
    """Return the middle node; for even lengths, the second middle."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def cycle_start(head):
    """Return the node where the cycle begins, or None."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None


def is_happy(number):
    """A happy number eventually reaches 1; unhappy ones cycle."""

    def next_number(value):
        return sum(int(digit) ** 2 for digit in str(value))

    slow = fast = number
    while True:
        slow = next_number(slow)
        fast = next_number(next_number(fast))
        if slow == fast:
            return slow == 1


# 1 -> 2 -> 3 -> 4
fourth = ListNode(4)
third = ListNode(3, fourth)
second = ListNode(2, third)
head = ListNode(1, second)

middle = find_middle(head)
print("middle:", middle.value)
print("has cycle:", has_cycle(head))

fourth.next = second   # create a cycle 4 -> 2
print("has cycle:", has_cycle(head))
print("cycle starts at:", cycle_start(head).value)

print("happy 19:", is_happy(19))
print("happy 2:", is_happy(2))

assert middle.value == 3
assert has_cycle(head) is True
assert cycle_start(head).value == 2
assert is_happy(19) is True
assert is_happy(2) is False

# TODO: implement `kth_from_end(head, k)` using two pointers spaced k apart.
