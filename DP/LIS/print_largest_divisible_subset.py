# Largest Divisible Subset
# Find the largest subset where every pair divides evenly.
# Sort first, then it is enough to check with the last picked element.
# Same as Print LIS, but the condition is arr[i] % arr[prev] == 0.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

import sys
sys.setrecursionlimit(20000)


class Solution:

    def lds(self,i,prev,arr,dp):

        if i == len(arr):
            return 0

        idx = (i,prev)
        if idx in dp:
            return dp[idx]

        not_pick = self.lds(i+1,prev,arr,dp)

        pick = 0
        if prev == -1 or arr[i] % arr[prev] == 0:
            pick = 1 + self.lds(i+1,i,arr,dp)

        dp[idx] = max(pick,not_pick)
        return dp[idx]

    def largest_divisible_subset(self,arr):

        arr = sorted(arr)
        dp = {}
        result = []
        prev = -1

        for i in range(len(arr)):

            not_pick = self.lds(i+1,prev,arr,dp)

            if prev == -1 or arr[i] % arr[prev] == 0:
                pick = 1 + self.lds(i+1,i,arr,dp)

                if pick >= not_pick:
                    result.append(arr[i])
                    prev = i

        return result


if __name__ == "__main__":

    sol = Solution()
    arr = [1,16,7,8,4]
    print(sol.largest_divisible_subset(arr))