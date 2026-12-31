# Count Partitions with Given Difference
# Count the ways to split the array into two groups with s1 - s2 = d.
# s1 + s2 = total, so s2 = (total - d) / 2.
# This becomes: count subsets with sum s2.
#
# TC: O(n*sum(arr))
# SC: O(n*sum(arr)) for dp + O(n) recursion stack

class Solution:

    def count_subsets(self,i,target,arr,dp):

        if i == -1:
            return target == 0

        idx = (i,target)
        if idx in dp:
            return dp[idx]

        not_pick = self.count_subsets(i-1,target,arr,dp)
        pick = self.count_subsets(i-1,target-arr[i],arr,dp)

        dp[idx] = pick + not_pick
        return dp[idx]

    def can_partition(self,arr,d):

        total = sum(arr) - d

        if total <0 or total % 2 == 1:
            return False
        
        dp = {}
        n = len(arr)
        return self.count_subsets(n-1,total//2,arr,dp)


if __name__ == "__main__":

    sol = Solution()
    arr = [5,2,6,4]
    d = 3
    ans = sol.can_partition(arr,d)
    print(ans)