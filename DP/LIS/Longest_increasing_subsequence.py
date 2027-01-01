# Longest Increasing Subsequence
# Find the length of the longest strictly increasing subsequence.
# State is (i, prev), where prev is the index of the last picked element.
# Pick arr[i] if it is bigger than arr[prev], or skip it. Take the max.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:

    def lis(self,i,prev,arr,dp):

        if i == len(arr):
            return 0

        idx = (i,prev)
        if idx in dp:
            return dp[idx]

        not_pick = self.lis(i+1,prev,arr,dp)

        pick = 0
        if prev == -1 or arr[i] > arr[prev]:
            pick = 1 + self.lis(i+1,i,arr,dp)

        dp[idx] = max(pick,not_pick)
        return dp[idx]

    def lower_bound(self,tails,num):

        low = 0
        high = len(tails) - 1
        ans = len(tails)

        while low <= high:
            mid = (low + high) // 2
            if tails[mid] >= num:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans
    
# Longest Increasing Subsequence (Binary Search)
# tails[k] = smallest ending value of an increasing subsequence of length k+1.
# If num is bigger than the last tail, append it.
# Otherwise replace the first tail >= num. The answer is len(tails).
#
# TC: O(n log n)
# SC: O(n)

    def lis_bs(self,arr):

        tails = []
        n = len(arr)
        for num in arr:
            pos = self.lower_bound(tails,num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num
        
        return len(tails)


if __name__ == "__main__":

    sol = Solution()
    arr = [10,9,2,5,3,7,101,18]
    dp = {}
    ans = sol.lis(0,-1,arr,dp)
    ans2 = sol.lis_bs(arr)
    print(ans)
    print(ans2)