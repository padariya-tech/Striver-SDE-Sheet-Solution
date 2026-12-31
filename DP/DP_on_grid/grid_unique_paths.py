# Unique Paths
# Count the paths from top-left to bottom-right, moving only right or down.
# paths(i,j) = paths(i-1,j) + paths(i,j-1)
#
# TC: O(m*n)
# SC: O(m*n) for dp + O(m+n) recursion stack

class Solution:
    def unique_paths(self,i,j,dp):


        if i == 0 and j == 0:
            return 1
        
        if i < 0 or j < 0 :
            return 0
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]
        left = self.unique_paths(i-1,j,dp)
        right = self.unique_paths(i,j-1,dp)

        ans = left+right
        dp[idx] = ans
        return ans

if __name__ == "__main__":

    sol = Solution()
    m = 3
    n = 7
    dp = {}
    ans = sol.unique_paths(m-1,n-1,dp)
    print(ans)