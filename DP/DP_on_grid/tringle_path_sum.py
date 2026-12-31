# Triangle Minimum Path Sum
# Go from the top to any cell in the last row, moving to j or j+1 each time.
# Find the minimum path sum.
# cost(i,j) = arr[i][j] + min(cost(i+1,j), cost(i+1,j+1))
#
# TC: O(n*n), n = number of rows
# SC: O(n*n) for dp + O(n) recursion stack

class Solution:
    def min_tringle_sum(self,i,j,arr,dp):

        if i == len(arr) - 1:
            return arr[i][j]
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]

        down = self.min_tringle_sum(i+1,j,arr,dp)
        diagonal = self.min_tringle_sum(i+1,j+1,arr,dp)

        ans = arr[i][j] + min(down,diagonal)

        dp[idx] = ans
        return ans


if __name__ == "__main__":

    sol = Solution()
    arr = [[2],[3,4],[6,5,7],[4,1,8,3]]
    dp = {}
    ans = sol.min_tringle_sum(0,0,arr,dp)
    print(ans)