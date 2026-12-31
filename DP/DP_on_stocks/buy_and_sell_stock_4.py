# Best Time to Buy and Sell Stock IV
# At most k transactions. Same as Stock III, but cap starts at k.
#
# TC: O(n*2*k) = O(n*k)
# SC: O(n*2*k) for dp + O(n) recursion stack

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
    stocks = [3,2,6,5,0,3]
    dp = {}
    k = 2
    ans = sol.max_profit(0,1,k,stocks,dp)

    print(ans)