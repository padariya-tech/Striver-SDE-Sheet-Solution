from typing import List

# Set Matrix Zeroes (LeetCode 73)
# If matrix[i][j] == 0, set its entire row i and column j to 0 (in place).
#
# Why not set zeros directly while scanning?
# -> newly written zeros would look like original zeros and wipe out
#    extra rows/columns. So first MARK, then SET.


class Solution:

    # Approach 1: Row and column marker arrays
    # row[i] = 1 -> row i has a zero,  col[j] = 1 -> column j has a zero
    # TC: O(n * m)  SC: O(n + m)
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])

        row = [0] * n
        col = [0] * m

        # pass 1: mark rows and columns that contain a zero
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    row[i] = 1
                    col[j] = 1

        # pass 2: set cell to 0 if its row or column is marked
        for i in range(n):
            for j in range(m):
                if row[i] or col[j]:
                    matrix[i][j] = 0

    # Approach 2: Use first row and first column as markers (optimal)
    # matrix[0][j] = 0 -> column j has a zero
    # matrix[i][0] = 0 -> row i has a zero
    # Problem: matrix[0][0] is shared by row 0 and column 0
    # -> use matrix[0][0] for ROW 0, and a separate variable col0 for COLUMN 0
    # TC: O(n * m)  SC: O(1)
    def setZeroesOptimal(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])
        col0 = 1    # 0 means column 0 must become zero

        # pass 1: mark in first row / first column
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0          # mark row i
                    if j == 0:
                        col0 = 0              # mark column 0 separately
                    else:
                        matrix[0][j] = 0      # mark column j

        # pass 2: fill inner cells (1..n-1, 1..m-1) using markers
        # done BEFORE first row/col, so markers are not overwritten early
        for i in range(1, n):
            for j in range(1, m):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # pass 3: first row (its marker is matrix[0][0])
        if matrix[0][0] == 0:
            for j in range(m):
                matrix[0][j] = 0

        # pass 4: first column (its marker is col0)
        if col0 == 0:
            for i in range(n):
                matrix[i][0] = 0


if __name__ == "__main__":

    # Example:
    # [1, 1, 1]        [1, 0, 1]
    # [1, 0, 1]   ->   [0, 0, 0]
    # [1, 1, 1]        [1, 0, 1]
    sol = Solution()

    matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(matrix)
    print("Approach 1:", matrix)

    # Example with zero in first row and first column:
    # [0, 1, 2, 0]        [0, 0, 0, 0]
    # [3, 4, 5, 2]   ->   [0, 4, 5, 0]
    # [1, 3, 1, 5]        [0, 3, 1, 0]
    matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    sol.setZeroesOptimal(matrix)
    print("Approach 2:", matrix)
