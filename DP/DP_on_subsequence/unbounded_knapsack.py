# Unbounded Knapsack
# Get the maximum value in a bag of capacity W. Items can be reused.
# Pick the item and stay at i, or move to i-1. Take the max.
#
# TC: O(n*W)
# SC: O(n*W) for dp + O(n+W) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:

    def unbounded_knapsack(self,i,W,wt,val,dp):

        if i == -1:
            return 0

        idx = (i,W)
        if idx in dp:
            return dp[idx]

        not_pick = self.unbounded_knapsack(i-1,W,wt,val,dp)
        pick = 0
        if wt[i] <= W:
            pick = val[i] + self.unbounded_knapsack(i,W-wt[i],wt,val,dp)

        dp[idx] = max(pick,not_pick)
        return dp[idx]


if __name__ == "__main__":

    sol = Solution()
    wt = [2,4,6]
    val = [5,11,13]
    W = 10
    dp = {}
    n = len(wt)
    print(sol.unbounded_knapsack(n-1,W,wt,val,dp))