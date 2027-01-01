# Print Longest Increasing Subsequence
# Return the elements of the longest strictly increasing subsequence.
# Find the best lengths with memoization, state is (i, prev).
# Then walk from the start and pick an element whenever picking is optimal.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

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
    
    def print_lis(self,arr):

        dp = {}
        result = []
        prev = -1

        for i in range(len(arr)):

            not_pick = self.lis(i+1,prev,arr,dp)

            if prev == -1 or arr[i] > arr[prev]:
                pick = 1 + self.lis(i+1,i,arr,dp)

                if pick >= not_pick:

                    result.append(arr[i])
                    prev = i

        return result

if __name__ == "__main__":

    sol = Solution()
    arr = [10,9,2,5,3,7,101,18]
    print(sol.print_lis(arr))