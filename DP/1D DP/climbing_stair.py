# Climbing Stairs
# Count the ways to reach stair n by climbing 1 or 2 stairs at a time.
# ways(n) = ways(n-1) + ways(n-2)
#
# TC: O(n) with memoization
# SC: O(n) for dp + O(n) recursion stack

class Solution:
    def helper(self,n,dp):
        if n == 1:
            return 1
        if n == 2:
            return 2
        if n <= 0:
            return 0

        if n in dp:
            return dp[n]

        dp[n] = self.helper(n-1,dp) + self.helper(n-2,dp)
        return dp[n]
    
    def climbStairs(self, n: int) -> int:
        dp = {}

        ans = self.helper(n,dp)
        return ans


if __name__ == "__main__":
    sol = Solution()
    n = 5
    answer = sol.climbStairs(n)

    print(answer)