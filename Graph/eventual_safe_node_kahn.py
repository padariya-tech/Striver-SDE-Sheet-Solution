from typing import List
from collections import deque

# Eventual Safe States using Kahn's Algorithm (BFS topological sort)
#
# Safe node  = every path from it ends at a terminal node (outdegree 0).
# Unsafe     = it is in a cycle or leads into a cycle.
#
# Intuition:
#   Terminal nodes are safe for sure. A node is safe if ALL its outgoing
#   edges go to safe nodes. So we want to work BACKWARDS from terminal nodes.
#
#   Kahn's algo peels off nodes with INdegree 0, but here we care about
#   OUTdegree 0 (terminal nodes). So we REVERSE every edge:
#       original u -> v   becomes   v -> u
#   Now terminal nodes have indegree 0 in the reversed graph.
#
#   Run Kahn's on the reversed graph:
#     - indegree[u] in reversed graph = outdegree[u] in original graph
#       = number of outgoing edges of u that are NOT yet proven safe.
#     - when a safe node v is popped, every u that pointed to v loses one
#       "unproven" edge -> indegree[u] -= 1.
#     - indegree[u] hits 0  =>  ALL of u's edges go to safe nodes  =>  u is safe.
#
#   Nodes in/leading to a cycle never reach indegree 0 (the cycle edges never
#   get removed), so they never enter the queue -> unsafe.
#
#   Answer must be sorted, so sort the topo order at the end.
#
# Time:  O(V + E) for reversing + Kahn's, plus O(V log V) for sorting
# Space: O(V + E) for the reversed graph


class Solution:
    def eventualSafeNodes(self, adj_list: List[List[int]]) -> List[int]:
        n = len(adj_list)

        # 1. Reverse the graph and compute indegree (in reversed graph)
        rev_adj = [[] for _ in range(n)]
        indegree = [0] * n

        for u in range(n):
            for v in adj_list[u]:
                rev_adj[v].append(u)   # u -> v becomes v -> u
                indegree[u] += 1       # = outdegree of u in original graph

        # 2. Terminal nodes (indegree 0 in reversed graph) are safe
        q = deque()
        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        # 3. Kahn's algorithm
        safe_nodes = []
        while q:
            node = q.popleft()
            safe_nodes.append(node)

            for neighbor in rev_adj[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    q.append(neighbor)

        # 4. Answer must be in ascending order
        safe_nodes.sort()
        return safe_nodes


if __name__ == "__main__":
    sol = Solution()

    tests = [
        # 0->1->3->0 is a cycle, so 0, 1, 3 are unsafe
        ([[1, 2], [2, 3], [5], [0], [5], [], []], [2, 4, 5, 6]),
        # 0->1->2->3->0 cycle; 4 is the only terminal node
        ([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []], [4]),
        # no edges at all -> every node is terminal -> all safe
        ([[], [], []], [0, 1, 2]),
        # self loop on 0 -> unsafe
        ([[0], []], [1]),
    ]

    for graph, expected in tests:
        ans = sol.eventualSafeNodes(graph)
        status = "PASS" if ans == expected else "FAIL"
        print(f"{status}: {graph} -> {ans} (expected {expected})")
