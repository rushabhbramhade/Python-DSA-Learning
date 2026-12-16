"""Practice: Tree Traversal.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_symmetric(root):
    """Return True when the tree is a mirror of itself.

    Expected tree:      1
                       / \
                      2   2
                     / \ / \
                    3  4 4  3
    """
    # TODO: compare left and right subtrees with a helper.
    pass


def diameter(root):
    """Return the length of the longest path between any two nodes.

    The length is counted in edges, not nodes.
    Expected: 1 -> 2 -> 3 chain -> 2
    """
    # TODO: use postorder and track the best height sum.
    pass


if __name__ == "__main__":
    # tree = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
    #                TreeNode(2, TreeNode(4), TreeNode(3)))
    # assert is_symmetric(tree) is True
    # chain = TreeNode(1, TreeNode(2, TreeNode(3)))
    # assert diameter(chain) == 2
    print("Fill in the TODOs, then uncomment the asserts.")
