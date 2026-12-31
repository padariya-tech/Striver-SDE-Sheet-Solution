# Best Time to Buy and Sell Stock III
# At most 2 transactions.
# State is (day, can_buy, cap), where cap is the transactions left.
# cap goes down by 1 on each sell.
#
# TC: O(n*2*2) = O(n)
# SC: O(n*2*2) for dp + O(n) recursion stack

class Solution:
    def max_profit(self,day,can_buy,cap,stocks,dp):

        if day == len(stocks) or cap == 0:
            return 0
        
        idx = (day,can_buy,cap)
        if idx in dp:
            return dp[idx]

        if can_buy == 1:

            buy = - stocks[day] + self.max_profit(day+1,0,cap,stocks,dp)
            skip = self.max_profit(day+1,1,cap,stocks,dp)
            dp[idx] = max(buy,skip)

        else:

            sell = stocks[day] + self.max_profit(day+1,1,cap-1,stocks,dp)
            skip = self.max_profit(day+1,0,cap,stocks,dp)
            dp[idx] = max(sell,skip)

        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    stocks = [3,3,5,0,0,3,1,4]
    dp = {}
    ans = sol.max_profit(0,1,2,stocks,dp)

    print(ans)