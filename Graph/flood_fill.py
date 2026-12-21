from typing import List
from collections import deque

# Flood Fill (LeetCode 733)
# Given image[sr][sc], change the color of that pixel AND every pixel connected
# to it (up/down/left/right) that has the SAME original color, to `color`.
#
# Intuition: it's the "paint bucket" tool. Start at (sr, sc) and spread to
# 4-directional neighbours that have the starting color. That's just a
# DFS/BFS on a grid, where the image itself acts as the visited array
# (once a pixel is recolored it no longer matches the original color).
#
# Edge case: if original color == new color, return immediately, otherwise
# recolored pixels still "match" and DFS/BFS loops forever.
#
# Time:  O(n * m)  each pixel is visited at most once
# Space: O(n * m)  recursion stack / queue in the worst case
#        (+ O(n * m) for the copy, to avoid modifying the input)


class Solution:
    # ---------------- DFS ----------------
    def dfs(self, row, col, ans, image, new_color, init_color, del_row, del_col):
        ans[row][col] = new_color
        n = len(image)
        m = len(image[0])

        for k in range(4):
            new_row = row + del_row[k]
            new_col = col + del_col[k]
            if (0 <= new_row < n and 0 <= new_col < m
                    and image[new_row][new_col] == init_color
                    and ans[new_row][new_col] != new_color):
                self.dfs(new_row, new_col, ans, image, new_color, init_color, del_row, del_col)

    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        init_color = image[sr][sc]
        ans = [row[:] for row in image]  # don't modify the input

        if init_color == color:
            return ans

        del_row = [-1, 0, 1, 0]
        del_col = [0, 1, 0, -1]
        self.dfs(sr, sc, ans, image, color, init_color, del_row, del_col)
        return ans

    # ---------------- BFS ----------------
    def floodFillBFS(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        n = len(image)
        m = len(image[0])
        init_color = image[sr][sc]
        ans = [row[:] for row in image]

        if init_color == color:
            return ans

        del_row = [-1, 0, 1, 0]
        del_col = [0, 1, 0, -1]

        q = deque()
        q.append((sr, sc))
        ans[sr][sc] = color  # mark when pushing, so a cell is never queued twice

        while q:
            row, col = q.popleft()
            for k in range(4):
                new_row = row + del_row[k]
                new_col = col + del_col[k]
                if (0 <= new_row < n and 0 <= new_col < m
                        and ans[new_row][new_col] == init_color):
                    ans[new_row][new_col] = color
                    q.append((new_row, new_col))

        return ans


if __name__ == "__main__":
    sol = Solution()

    tests = [
        # (image, sr, sc, color, expected)
        ([[1, 1, 1],
          [1, 1, 0],
          [1, 0, 1]], 1, 1, 2,
         [[2, 2, 2],
          [2, 2, 0],
          [2, 0, 1]]),           # bottom-right 1 is not connected

        ([[0, 0, 0],
          [0, 0, 0]], 0, 0, 0,
         [[0, 0, 0],
          [0, 0, 0]]),           # same color -> nothing changes

        ([[0, 0, 0],
          [0, 1, 1]], 1, 1, 1,
         [[0, 0, 0],
          [0, 1, 1]]),           # same color at start pixel

        ([[1]], 0, 0, 5, [[5]]),  # single pixel
    ]

    for image, sr, sc, color, expected in tests:
        dfs_ans = sol.floodFill(image, sr, sc, color)
        bfs_ans = sol.floodFillBFS(image, sr, sc, color)
        status = "PASS" if dfs_ans == expected and bfs_ans == expected else "FAIL"
        print(f"{status}: start=({sr},{sc}) color={color} -> {dfs_ans}")
