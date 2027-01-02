# Print Longest Common Subsequence
# Return the longest subsequence present in both strings.
# Find the best lengths with memoization, state is (i, j).
# Then walk from the end: take matching letters, otherwise follow the bigger side.
#
# TC: O(n*m)
# SC: O(n*m) for dp + O(n+m) recursion stack

class Solution:

    def lcs(self,i,j,s1,s2,dp):

        if i == -1 or j == -1:
            return 0
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]
        
        if s1[i] == s2[j]:
            dp[idx] = 1 + self.lcs(i-1,j-1,s1,s2,dp)
        else:
            skip_s1 = self.lcs(i-1,j,s1,s2,dp)
            skip_s2 = self.lcs(i,j-1,s1,s2,dp)
            dp[idx] = max(skip_s1,skip_s2)
        
        return dp[idx]
    
    def print_lcs(self,s1,s2):

        dp = {}
        result = []
        i = len(s1) - 1
        j = len(s2) - 1

        while i>=0 and j >= 0:

            if s1[i] == s2[j]:
                result.append(s1[i])
                i -= 1
                j -= 1
        
            elif self.lcs(i-1,j,s1,s2,dp) >= self.lcs(i,j-1,s1,s2,dp):

                i -= 1
            
            else:
                
                j -= 1

        result.reverse()
        return "".join(result)
    
if __name__ == "__main__":

    sol = Solution()
    s1 = "abcde"
    s2 = "bdgek"

    print(sol.print_lcs(s1,s2))