"""Union-find with path compression and union by rank."""


class UnionFind:
    """Disjoint set with path compression and union by rank."""

    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, node):
        """Return the representative of the set containing node."""
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])   # path compression
        return self.parent[node]

    def union(self, first, second):
        """Merge the sets containing first and second."""
        root_first = self.find(first)
        root_second = self.find(second)
        if root_first == root_second:
            return False

        if self.rank[root_first] < self.rank[root_second]:
            root_first, root_second = root_second, root_first

        self.parent[root_second] = root_first
        if self.rank[root_first] == self.rank[root_second]:
            self.rank[root_first] += 1
        self.components -= 1
        return True

    def connected(self, first, second):
        return self.find(first) == self.find(second)


uf = UnionFind(6)
uf.union(0, 1)
uf.union(1, 2)
uf.union(3, 4)

print("0 connected to 2:", uf.connected(0, 2))
print("0 connected to 4:", uf.connected(0, 4))
print("components:", uf.components)

assert uf.connected(0, 2) is True
assert uf.connected(0, 4) is False
assert uf.components == 3
assert uf.union(0, 4) is True
assert uf.connected(0, 4) is True
assert uf.components == 2

# TODO: implement a trie with insert, search and starts_with.
