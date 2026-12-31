# 0/1 Knapsack
# Get the maximum value in a bag of capacity w, using each item at most once.
# Pick the item if it fits (go to i-1) or skip it. Take the max.
#
# TC: O(n*w)
# SC: O(n*w) for dp + O(n) recursion stack

class Solution:
    def knapsack(self,i,w,wt,val,dp):

        if i == -1:
            return 0
        
        idx = (i,w)
        if idx in dp:
            return dp[idx]
        
        not_pick = self.knapsack(i-1,w,wt,val,dp)

        pick = 0
        if w >= wt[i]:
            pick = val[i]+self.knapsack(i-1,w-wt[i],wt,val,dp)

        dp[idx] = max(pick,not_pick)

        return dp[idx]

if __name__ == "__main__":

    sol = Solution()
    wt = [1,2,4,5]
    val = [5,4,8,6]
    w = 5
    dp = {}
    n = len(wt)
    print(sol.knapsack(n-1,w,wt,val,dp))