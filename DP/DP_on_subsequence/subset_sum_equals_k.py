# Subset Sum Equals K
# Check if any subset adds up to exactly the target.
# Pick or skip each element. True if either choice works.
#
# TC: O(n*sum(arr))
# SC: O(n*sum(arr)) for dp + O(n) recursion stack

class Solution:

    def subset_sum(self,i,target,arr,dp):

        if i == -1:
            return target == 0

        idx = (i,target)
        if idx in dp:
            return dp[idx]

        not_pick = self.subset_sum(i-1,target,arr,dp)
        pick = self.subset_sum(i-1,target-arr[i],arr,dp)

        dp[idx] = pick or not_pick
        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    arr = [1,2,3]
    target = 4
    dp = {}
    n = len(arr)
    ans = sol.subset_sum(n-1,target,arr,dp)
    print(ans)