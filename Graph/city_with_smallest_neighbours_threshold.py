# Find the City With the Smallest Number of Neighbours at a Threshold Distance
#
# Intuition:
#   For every city we need to know how many other cities are reachable with
#   shortest distance <= threshold. That needs shortest distance between EVERY
#   pair of cities -> Floyd-Warshall (all-pairs shortest path).
#   Once we have the dist matrix, just count dist[i][j] <= threshold for each i.
#   Tie -> return the city with the LARGEST index.
#
# Steps:
#   1. dist[i][j] = inf, dist[i][i] = 0
#   2. fill edge weights in BOTH directions (graph is undirected)
#   3. Floyd-Warshall: try every city k as an intermediate
#   4. for each city count reachable cities within threshold,
#      use <= while comparing counts so a later (larger) city wins ties
#
# Time:  O(V^3) for Floyd-Warshall + O(V^2) for counting  -> O(V^3)
# Space: O(V^2) for the dist matrix
#
# Note: Dijkstra from every city also works -> O(V * E log V), better for sparse graphs.


class Solution:
    def findTheCity(self, n, edges, distanceThreshold):

        INF = float('inf')

        # Step 1: initialise distance matrix
        dist = [[INF] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0

        # Step 2: undirected edges -> fill both directions
        for u, v, wt in edges:
            dist[u][v] = wt
            dist[v][u] = wt

        # Step 3: Floyd-Warshall
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        # Step 4: count neighbours within threshold for every city
        min_count = n          # more than any possible count (max is n-1)
        answer = -1

        for i in range(n):
            count = 0
            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count += 1

            # <= so that on a tie the larger index replaces the answer
            if count <= min_count:
                min_count = count
                answer = i

        return answer


if __name__ == "__main__":

    sol = Solution()

    # Example 1 -> expected 3
    n = 4
    edges = [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]]
    distanceThreshold = 4
    print(sol.findTheCity(n, edges, distanceThreshold))

    # Example 2 -> expected 0
    n = 5
    edges = [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]]
    distanceThreshold = 2
    print(sol.findTheCity(n, edges, distanceThreshold))
