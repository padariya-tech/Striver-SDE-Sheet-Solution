# Minimum Insertions to Make a String Palindrome
# Find the fewest letters to insert so the string becomes a palindrome.
# Keep the longest palindromic subsequence, its letters need no insertion.
# Every other letter needs one matching copy, so the answer is n - LPS.
# LPS = LCS of s and its reverse.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

import sys
sys.setrecursionlimit(20000)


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

    def min_insertions(self,s):

        rev = s[::-1]
        n = len(s)
        dp = {}
        lps = self.lcs(n-1,n-1,s,rev,dp)

        return n - lps


if __name__ == "__main__":

    sol = Solution()
    s = "mbadm"
    print(sol.min_insertions(s))