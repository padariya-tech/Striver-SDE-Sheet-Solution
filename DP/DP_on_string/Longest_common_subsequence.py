# Longest Common Subsequence
# Find the length of the longest subsequence present in both strings.
# State is (i, j): LCS of s1[0..i] and s2[0..j].
# If letters match, take 1 + (i-1, j-1).
# Otherwise skip a letter from either string and take the max.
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

if __name__ == "__main__":

    sol = Solution()
    s1 = "abcde"
    s2 = "ace"
    dp = {}
    n = len(s1)
    m = len(s2)
    print(sol.lcs(n-1,m-1,s1,s2,dp))
