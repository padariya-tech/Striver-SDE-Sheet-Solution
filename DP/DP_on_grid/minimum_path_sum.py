# Minimum Path Sum
# Find the smallest sum path from top-left to bottom-right,
# moving only right or down.
# cost(i,j) = grid[i][j] + min(cost(i-1,j), cost(i,j-1))
#
# TC: O(m*n)
# SC: O(m*n) for dp + O(m+n) recursion stack

class Solution:
    def min_path_sum(self,i,j,grid,dp):

        if i < 0 or j < 0:
            return float('inf')
        
        if i == 0 and j == 0:
            return grid[i][j]
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]

        left = self.min_path_sum(i-1,j,grid,dp)
        right = self.min_path_sum(i,j-1,grid,dp)

        total = grid[i][j] + min(left,right)
        dp[idx] = total
        return total


if __name__ == "__main__":

    sol = Solution()
    grid = [[1,3,1],[1,5,1],[4,2,1]]
    m = len(grid)
    n = len(grid[0])
    dp = {}
    ans = sol.min_path_sum(m-1,n-1,grid,dp)
    print(ans)