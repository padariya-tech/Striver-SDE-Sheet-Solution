# Count Subsets with Sum K
# Count the subsets that add up to exactly k.
# Pick or skip each element and add both counts.
#
# TC: O(n*sum(arr))
# SC: O(n*sum(arr)) for dp + O(n) recursion stack

class Solution:

    def count_subsets(self,i,target,arr,dp):

        if i == -1:
            return 1 if target == 0 else 0

        idx = (i,target)
        if idx in dp:
            return dp[idx]

        not_pick = self.count_subsets(i-1,target,arr,dp)
        pick = self.count_subsets(i-1,target-arr[i],arr,dp)

        dp[idx] = pick + not_pick
        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    arr = [1,2,2,3]
    target = 3
    dp = {}
    n = len(arr)
    ans = sol.count_subsets(n-1,target,arr,dp)
    print(ans)