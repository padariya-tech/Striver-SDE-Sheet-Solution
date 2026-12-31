# Coin Change II
# Count the combinations of coins that make the amount. Coins can be reused.
# Use the coin and stay at i, or move to i-1. Add both counts.
#
# TC: O(n*amount)
# SC: O(n*amount) for dp + O(n+amount) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:

    def count_ways(self,i,target,coins,dp):

        if i == -1:
            return 1 if target == 0 else 0

        idx = (i,target)
        if idx in dp:
            return dp[idx]

        not_pick = self.count_ways(i-1,target,coins,dp)
        pick = 0
        if coins[i] <= target:
            pick = self.count_ways(i,target-coins[i],coins,dp)

        dp[idx] = pick + not_pick
        return dp[idx]


if __name__ == "__main__":

    sol = Solution()
    coins = [1,2,5]
    amount = 5
    dp = {}
    n = len(coins)
    print(sol.count_ways(n-1,amount,coins,dp))