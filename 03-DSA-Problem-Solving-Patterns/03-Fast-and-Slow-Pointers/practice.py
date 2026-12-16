"""Practice: Fast and Slow Pointers.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def is_happy(number):
    """Return True when the number is happy.

    Replace the number with the sum of the squares of its digits.
    Happy numbers reach 1; unhappy numbers enter a cycle.
    Expected: 19 -> True, 2 -> False
    """
    # TODO: use slow and fast transformations.
    pass


class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def kth_from_end(head, k):
    """Return the k-th node from the end (1-indexed).

    Expected: 1 -> 2 -> 3 -> 4, k=2 -> node with value 3
    """
    # TODO: move fast k steps first, then move both until fast is None.
    pass


if __name__ == "__main__":
    # assert is_happy(19) is True
    # assert is_happy(2) is False
    # node = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    # assert kth_from_end(node, 2).value == 3
    print("Fill in the TODOs, then uncomment the asserts.")
