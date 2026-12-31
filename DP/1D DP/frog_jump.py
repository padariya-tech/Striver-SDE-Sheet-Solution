# Frog Jump
# Frog jumps 1 or 2 stones at a time, cost is the height difference.
# Find the minimum cost to reach the last stone.
# At each stone take the min of the 1-step and 2-step jump.
#
# TC: O(n)
# SC: O(n) for dp + O(n) recursion stack

class Solution:

    def frog_jump(self,i,arr,dp):

        if i==0:
            return 0
        idx = i
        if idx in dp:
            return dp[idx]
        left = self.frog_jump(i-1,arr,dp) + abs(arr[i]-arr[i-1])
        right = float("inf")
        if i > 1:
            right = self.frog_jump(i-2,arr,dp) + abs(arr[i] - arr[i-2])

        dp[idx] = min(left,right)
        return dp[idx]
        

if __name__ == "__main__":

    sol = Solution()
    arr= [10,20,30,10]
    dp = {}
    n = len(arr)
    ans = sol.frog_jump(n-1,arr,dp)
    print(ans)