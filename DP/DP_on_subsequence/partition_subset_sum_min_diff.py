# Partition Subset with Minimum Sum Difference
# Split the array into two groups with the smallest difference of sums.
# Track s1, the sum of group 1. The difference is |total - 2*s1|.
# Put each element in group 1 or group 2 and take the min.
#
# TC: O(n*sum(arr))
# SC: O(n*sum(arr)) for dp + O(n) recursion stack

class Solution:

    def min_diff(self,i,s1,total,arr,dp):

        # every element is placed: find the difference
        if i == -1:
            return abs(total - 2*s1)

        idx = (i,s1)
        if idx in dp:
            return dp[idx]

        not_pick = self.min_diff(i-1,s1,total,arr,dp)
        pick = self.min_diff(i-1,s1+arr[i],total,arr,dp)

        dp[idx] = min(pick,not_pick)
        return dp[idx]


if __name__ == "__main__":

    sol = Solution()
    arr = [1,6,11,5]
    total = sum(arr)
    dp = {}
    n = len(arr)
    ans = sol.min_diff(n-1,0,total,arr,dp)
    print(ans)