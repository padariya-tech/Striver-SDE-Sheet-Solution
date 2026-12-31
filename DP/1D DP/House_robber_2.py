# House Robber II
# Houses are in a circle, so the first and last cannot both be robbed.
# Find the maximum money without robbing two adjacent houses.
# Solve twice (skip last house, skip first house) and take the max.
#
# TC: O(n)
# SC: O(n) for dp + O(n) recursion stack

class Solution:

    def max_sum(self,i,arr,dp):
        
        if i < 0:
            return 0
        
        if i == 0:
            return arr[i]
        
        idx = i
        if idx in dp:
            return dp[idx]
        
        pick = arr[i] + self.max_sum(i-2,arr,dp)

        not_pick = self.max_sum(i-1,arr,dp)

        dp[idx] = max(pick , not_pick)

        return dp[idx]
    

    def house_robber_2(self,arr):

        n = len(arr)
        if n == 1:
            return arr[0]
        
        skip_last = self.max_sum(n-2,arr[:-1],{})
        skip_first = self.max_sum(n-2,arr[1:],{})

        return max(skip_last,skip_first)


if __name__ == "__main__":

    sol = Solution()
    arr = [2,3,2]
    ans = sol.house_robber_2(arr)
    print(ans)