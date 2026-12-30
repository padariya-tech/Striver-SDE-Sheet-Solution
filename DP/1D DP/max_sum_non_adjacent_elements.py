class Solution:
    def max_sum(self,i,arr,dp):

        if i < 0 :
            return 0
        
        if i == 0:
            return arr[i]
        
        idx = i
        if idx in dp:
            return dp[idx]
        
        pick = arr[i] + self.max_sum(i-2,arr,dp)
        not_pick = self.max_sum(i-1,arr,dp)

        dp[idx] = max(pick,not_pick)
        return max(pick,not_pick)

if __name__ == "__main__":

    sol = Solution()
    arr = [2,1,4,9]
    dp = {}
    n = len(arr)
    ans = sol.max_sum(n-1,arr,dp)
    print(ans)