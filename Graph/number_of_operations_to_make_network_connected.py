from typing import List

# Number of Operations to Make Network Connected  (DSU)
#
# Intuition:
#   If the network has C components, we need exactly C-1 cables to join them.
#   While processing connections, an edge whose endpoints are ALREADY in the
#   same component is redundant (extra) -> it can be pulled out and reused
#   to join two different components.
#
# Steps:
#   1. for every connection (u, v):
#        - different ultimate parents -> union them
#        - same ultimate parent       -> extra += 1
#   2. components = number of nodes i with findUPar(i) == i
#   3. need = components - 1
#      extra >= need -> return need, else -1
#
# Shortcut: n nodes need at least n-1 edges to be connected,
#           so if len(connections) < n-1 -> answer is -1 directly.
#
# Time:  O(E * α(V)) for unions + O(V * α(V)) for counting components
# Space: O(V) for parent / size arrays


class DisjointSet:

    def __init__(self, n):
        self.size = [1] * (n + 1)   # n+1 size for 0 and 1 based indexing
        self.parent = [i for i in range(n + 1)]

    def findUPar(self, node):
        if node == self.parent[node]:
            return node
        # path compression
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    def unionBySize(self, u, v):
        ParU = self.findUPar(u)
        ParV = self.findUPar(v)

        if ParU == ParV:
            return

        if self.size[ParU] < self.size[ParV]:
            self.size[ParV] += self.size[ParU]
            self.parent[ParU] = ParV
        else:
            self.size[ParU] += self.size[ParV]
            self.parent[ParV] = ParU


class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:

        ds = DisjointSet(n)
        extra = 0

        # Step 1: process every cable
        for u, v in connections:
            if ds.findUPar(u) == ds.findUPar(v):
                extra += 1          # already connected -> redundant cable
            else:
                ds.unionBySize(u, v)

        # Step 2: count components (nodes are 0 .. n-1)
        components = 0
        for i in range(n):
            if ds.findUPar(i) == i:
                components += 1

        # Step 3: need components-1 cables
        need = components - 1
        if extra >= need:
            return need
        return -1


if __name__ == "__main__":

    sol = Solution()

    # expected 1
    print(sol.makeConnected(4, [[0, 1], [0, 2], [1, 2]]))

    # expected 2
    print(sol.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]))

    # expected -1 (only 4 cables, need at least 5 for 6 computers)
    print(sol.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2]]))
