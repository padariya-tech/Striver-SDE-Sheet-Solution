# Frog Jump with K Distance
# Same as Frog Jump, but the frog can jump up to k stones at a time.
# At each stone try all jumps from 1 to k and take the min cost.
#
# TC: O(n*k)
# SC: O(n) for dp + O(n) recursion stack

class Solution:

    def frog_jump_k(self,i,arr,dp,k):
        if i == 0:
            return 0
        
        idx = i
        if idx in dp:
            return dp[idx]
        ans = float("inf")
        for j in range(1,k+1):
            if i - j >=0 :
                val = self.frog_jump_k(i-j,arr,dp,k) + abs(arr[i] - arr[i-j])
                ans = min(ans,val)

        dp[idx] = ans
        return ans

if __name__ == "__main__":

    sol = Solution()
    arr = [10,30,40,50,20]
    k = 3
    dp = {}
    n = len(arr)
    ans = sol.frog_jump_k(n-1,arr,dp,k)
    print(ans)