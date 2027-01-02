# Longest Bitonic Subsequence
# Find the longest subsequence that strictly increases, then strictly decreases.
# State is (i, prev, down): down = 0 while going up, 1 while going down.
# A smaller element while going up makes prev the peak, so switch to down.
#
# TC: O(n*n*2) = O(n*n)
# SC: O(n*n*2) for dp + O(n) recursion stack

class Solution:

    def helper(self,i,prev,down,arr,dp):

        if i == len(arr):
            return 0
        
        idx = (i,prev,down)
        if idx in dp:
            return dp[idx]
        
        not_pick = self.helper(i+1,prev,down,arr,dp)

        pick = 0

        if prev == -1:
            pick = 1 + self.helper(i+1,i,down,arr,dp)
        elif down == 0 and arr[i] > arr[prev]:
            pick = 1+ self.helper(i+1,i,down,arr,dp)
        elif arr[i] < arr[prev]:
            pick = 1 + self.helper(i+1,i,1,arr,dp)

        dp[idx] = max(pick,not_pick)

        return dp[idx]

    def longest_bitonic(self,arr):

        dp = {}
        return self.helper(0,-1,0,arr,dp)

if __name__ == "__main__":

    sol = Solution()
    arr = [1,11,2,10,4,5,2,1]
    print(sol.longest_bitonic(arr))