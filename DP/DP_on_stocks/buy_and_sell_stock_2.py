class Solution:
    def max_profit(self,day,can_buy,stocks,dp):

        if day == len(stocks):
            return 0
        
        idx = (day,can_buy)
        if idx in dp:
            return dp[idx]

        if can_buy == 1:

            buy = - stocks[day] + self.max_profit(day+1,0,stocks,dp)
            skip = self.max_profit(day+1,1,stocks,dp)
            dp[idx] = max(buy,skip)

        else:

            sell = stocks[day] + self.max_profit(day+1,1,stocks,dp)
            skip = self.max_profit(day+1,0,stocks,dp)
            dp[idx] = max(sell,skip)

        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    stocks = [1,5,3,6]
    dp = {}
    ans = sol.max_profit(0,1,stocks,dp)

    print(ans)