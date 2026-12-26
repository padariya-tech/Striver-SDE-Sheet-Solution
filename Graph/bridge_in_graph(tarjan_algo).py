import sys
from typing import List

# DFS goes as deep as n nodes (e.g. a straight chain); Python's default limit is 1000
# Locally (Python 3.9) this works up to ~20k depth; deeper overflows the C stack
# and crashes -> for that, use an iterative DFS with an explicit stack.
sys.setrecursionlimit(10**6)

# Bridges in Graph (Tarjan's algorithm) — undirected graph
#
# Bridge = an edge whose removal splits the graph into more components.
#
# tin[node] = time DFS first reached node
# low[node] = smallest tin reachable from node's DFS subtree
#             WITHOUT using the edge to its parent
#
# Tree edge node -> neighbour:  low[node] = min(low[node], low[neighbour])
#   bridge if low[neighbour] > tin[node]
#   -> neighbour's subtree cannot climb back to node or above,
#      so this edge is its only connection
# Back edge (neighbour already visited, not parent):
#   low[node] = min(low[node], tin[neighbour])
#
# Parent edge is skipped, otherwise every child could "climb back"
# through the edge it came down and no edge would ever be a bridge.
# Note: skipping by parent NODE breaks with duplicate edges (u-v twice);
#       for multigraphs skip by edge id instead.
#
# Time:  O(V + E)
# Space: O(V + E) for adjacency list + O(V) recursion stack
class Solution:

    def __init__(self):
        self.timer = 1

    def dfs(self, node, parent, vis, edges, tin, low, bridges):

        vis[node] = 1

        tin[node] = self.timer
        low[node] = self.timer

        self.timer += 1

        for neighbour in edges[node]:

            # Ignore the edge we came from
            if neighbour == parent:
                continue

            # Forward/tree edge
            if vis[neighbour] == 0:

                self.dfs(
                    neighbour,
                    node,
                    vis,
                    edges,
                    tin,
                    low,
                    bridges
                )

                low[node] = min(low[node], low[neighbour])

                # Bridge condition
                if low[neighbour] > tin[node]:
                    bridges.append([node, neighbour])

            # Back edge
            else:

                low[node] = min(low[node], tin[neighbour])

    def criticalConnections(
        self,
        n: int,
        connections: List[List[int]]
    ) -> List[List[int]]:

        adj_list = [[] for _ in range(n)]

        for u, v in connections:
            adj_list[u].append(v)
            adj_list[v].append(u)

        vis = [0] * n
        tin = [0] * n
        low = [0] * n

        bridges = []

        for i in range(n):
            if vis[i] == 0:
                self.dfs(
                    i,
                    -1,
                    vis,
                    adj_list,
                    tin,
                    low,
                    bridges
                )

        return bridges
    
if __name__ == "__main__":
    n = 4 
    connections = [[0,1],[1,2],[2,0],[1,3]] 
    sol = Solution() 
    answer = sol.criticalConnections(n,connections) 
    print(answer)