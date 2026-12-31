# Cherry Pickup II
# Two robots start at the top-left and top-right corners and move down together.
# Find the maximum cherries collected (a shared cell counts once).
# State is (row, col1, col2). Try all 3*3 = 9 moves and take the max.
#
# TC: O(n*m*m*9), n = rows, m = columns
# SC: O(n*m*m) for dp + O(n) recursion stack

class Solution:
    def cherry_pickup_2(self,i,j1,j2,grid,dp):

        m = len(grid[0])

        if j1< 0 or j1 >= m or j2 < 0 or j2 >= m:
            return float("-inf")
        
        if j1 == j2:
            cherries = grid[i][j1]
        else:
            cherries = grid[i][j1] + grid[i][j2]

        if i == len(grid) - 1:
            return cherries
        
        idx = (i,j1,j2)
        if idx in dp:
            return dp[idx]
        
        best = float("-inf")
        for d1 in range(-1,2):
            for d2 in range(-1,2):
                val = self.cherry_pickup_2(i+1,j1+d1,j2+d2,grid,dp)
                best = max(best,val)

        dp[idx] = cherries + best
        return dp[idx]


if __name__ == "__main__":

    sol = Solution()
    grid = [[3,1,1],[2,5,1],[1,5,5],[2,1,1]]
    m = len(grid[0])
    dp = {}
    ans = sol.cherry_pickup_2(0,0,m-1,grid,dp)
    print(ans)