# Unique Paths II
# Same as Unique Paths, but some cells have obstacles (1 = blocked).
# A blocked cell has 0 paths.
#
# TC: O(m*n)
# SC: O(m*n) for dp + O(m+n) recursion stack

class Solution:
    def unique_paths_2(self,i,j,grid,dp):


        if i < 0 or j < 0 :
            return 0
        
        if grid[i][j] == 1:
            return 0
        
        if i == 0 and j == 0:
            return 1
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]
        left = self.unique_paths_2(i-1,j,grid,dp)
        right = self.unique_paths_2(i,j-1,grid,dp)

        ans = left+right
        dp[idx] = ans
        return ans

if __name__ == "__main__":

    sol = Solution()
    grid = [[0,0,0],[0,1,0],[0,0,0]]
    m = len(grid)
    n = len(grid[0])
    dp = {}
    ans = sol.unique_paths_2(m-1,n-1,grid,dp)
    print(ans)