# Best Time to Buy and Sell Stock I
# Buy once and sell once on a later day for the maximum profit.
# Track the minimum price so far and check the profit of selling each day.
#
# TC: O(n)
# SC: O(1)

class Solution:

    def max_profit(self, prices):
        
        min_price = prices[0]
        profit = 0

        for i in range(1,len(prices)):
            cost = prices[i] - min_price
            profit = max(profit,cost)
            min_price = min(min_price,prices[i])

        return profit

if __name__ == "__main__":

    sol = Solution()
    prices = [7,1,5,3,6,4]
    ans = sol.max_profit(prices)
    print(ans)