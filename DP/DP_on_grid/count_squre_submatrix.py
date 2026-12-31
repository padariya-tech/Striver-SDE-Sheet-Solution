# Count Square Submatrices with All Ones
# dp[i][j] = side of the largest all-ones square ending at (i,j),
# which is also the number of squares ending there.
# dp[i][j] = 1 + min(up, left, diagonal). The answer is the sum of all dp values.
#
# TC: O(m*n)
# SC: O(m*n) for dp

class Solution:

    def largest_square(self,i,j,matrix,dp):
        
        if i < 0 or j < 0 :
            return 0

        if matrix[i][j] == 0:
            return 0
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]
        
        up = self.largest_square(i-1,j,matrix,dp)
        left = self.largest_square(i,j-1,matrix,dp)
        diagonal = self.largest_square(i-1,j-1,matrix,dp)

        dp[idx] = 1 + min(up,left,diagonal)

        return dp[idx]


    def count_squares(self,matrix):

        m = len(matrix)
        n = len(matrix[0])

        dp = {}
        total = 0

        for i in range(m):
            for j in range(n):
                total += self.largest_square(i,j,matrix,dp)

        return total

if __name__ == "__main__":

    sol = Solution()
    matrix = [[0,1,1,1],[1,1,1,1],[0,1,1,1]]
    print(sol.count_squares(matrix))