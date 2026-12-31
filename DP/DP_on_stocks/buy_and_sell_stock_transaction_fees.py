# Best Time to Buy and Sell Stock with Transaction Fee
# Unlimited transactions, but pay a fee for each one.
# Same as Stock II, but subtract the fee when selling.
#
# TC: O(n*2) = O(n)
# SC: O(n*2) for dp + O(n) recursion stack

class Solution:
    def max_profit(self,day,can_buy,stocks,fee,dp):

        if day == len(stocks):
            return 0
        
        idx = (day,can_buy)
        if idx in dp:
            return dp[idx]

        if can_buy == 1:

            buy = - stocks[day] + self.max_profit(day+1,0,stocks,fee,dp)
            skip = self.max_profit(day+1,1,stocks,fee,dp)
            dp[idx] = max(buy,skip)

        else:

            sell = stocks[day] - fee + self.max_profit(day+1,1,stocks,fee,dp)
            skip = self.max_profit(day+1,0,stocks,fee,dp)
            dp[idx] = max(sell,skip)

        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    prices = [1,3,2,8,4,9]
    fee = 2
    dp = {}
    ans = sol.max_profit(0,1,prices,fee,dp)
    print(ans)