# Rod Cutting
# Cut a rod of length n into pieces to earn the maximum price.
# price[i] is the price of a piece of length i+1.
# Same as unbounded knapsack: cut a piece and stay at i, or move to i-1.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:
    def rod_cutting(self,i,length,price,dp):
        if i == -1:
            return 0
        
        idx = (i,length)
        if idx in dp:
            return dp[idx]

        not_pick = self.rod_cutting(i-1,length,price,dp)

        pick = 0
        piece = i+1
        if piece <= length:
            pick = price[i] + self.rod_cutting(i,length-piece,price,dp)

        dp[idx] = max(pick,not_pick)
        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    price = [1,5,8,9,10,17,17,20]
    dp = {}
    n = len(price)
    print(sol.rod_cutting(n-1,n,price,dp))