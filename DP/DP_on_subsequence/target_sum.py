# Target Sum
# Put + or - before every number and count the ways to make the target.
# Add or subtract each element and add both counts.
#
# TC: O(n*sum(arr))
# SC: O(n*sum(arr)) for dp + O(n) recursion stack

class Solution:

    def target_sum(self,i,target,arr,dp):

        if i == -1:
            return 1 if target == 0 else 0

        idx = (i,target)
        if idx in dp:
            return dp[idx]

        plus = self.target_sum(i-1,target-arr[i],arr,dp)
        minus = self.target_sum(i-1,target+arr[i],arr,dp)

        dp[idx] = plus + minus
        return dp[idx]


if __name__ == "__main__":

    sol = Solution()
    arr = [1,1,1,1,1]
    target = 3
    dp = {}
    n = len(arr)
    print(sol.target_sum(n-1,target,arr,dp))