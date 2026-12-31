# Partition Equal Subset Sum
# Check if the array can be split into two groups with equal sum.
# Each group must be total/2, so an odd total is not possible.
# This becomes: subset sum with target total/2.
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

    def can_partition(self,arr):

        total = sum(arr)

        if total % 2 == 1:
            return False
        
        dp = {}
        n = len(arr)
        return self.subset_sum(n-1,total//2,arr,dp)


if __name__ == "__main__":

    sol = Solution()
    arr = [1,5,11,5]
    ans = sol.can_partition(arr)
    print(ans)