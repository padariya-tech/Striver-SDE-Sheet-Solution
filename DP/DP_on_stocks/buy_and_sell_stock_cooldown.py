# Best Time to Buy and Sell Stock with Cooldown
# Unlimited transactions, but wait one day after selling before buying again.
# Same as Stock II, but selling goes to day+2.
#
# TC: O(n*2) = O(n)
# SC: O(n*2) for dp + O(n) recursion stack

class Solution:
    def max_profit(self,day,can_buy,stocks,dp):

        if day >= len(stocks):
            return 0
        
        idx = (day,can_buy)
        if idx in dp:
            return dp[idx]

        if can_buy == 1:

            buy = - stocks[day] + self.max_profit(day+1,0,stocks,dp)
            skip = self.max_profit(day+1,1,stocks,dp)
            dp[idx] = max(buy,skip)

        else:

            sell = stocks[day] + self.max_profit(day+2,1,stocks,dp)
            skip = self.max_profit(day+1,0,stocks,dp)
            dp[idx] = max(sell,skip)

        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    prices = [1,2,3,0,2]
    dp = {}
    ans = sol.max_profit(0,1,prices,dp)
    print(ans)