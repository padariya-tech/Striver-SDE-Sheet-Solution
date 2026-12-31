# Minimum Coins (Coin Change)
# Find the fewest coins that make the amount. Coins can be reused.
# Use the coin (1 + stay at i) or move to i-1. Take the min.
# Return -1 if the amount cannot be made.
#
# TC: O(n*amount)
# SC: O(n*amount) for dp + O(n+amount) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:

    def min_coins(self,i,target,coins,dp):
        
        if i == -1:
            return 0 if target == 0 else float("inf")
        
        idx = (i,target)
        if idx in dp:
            return dp[idx]
        
        not_pick = self.min_coins(i-1,target,coins,dp)

        pick = float("inf")
        if target >= coins[i]:
            pick = 1+self.min_coins(i,target-coins[i],coins,dp)

        dp[idx] = min(pick,not_pick)

        return dp[idx]

    def coin_change(self,coins,amount):

        dp ={}
        n = len(coins)
        ans = self.min_coins(n-1,amount,coins,dp)
        return -1 if ans == float("inf") else ans
    
if __name__ == "__main__":

    sol = Solution()
    coins = [1,2,5]
    amount = 11
    print(sol.coin_change(coins,amount))