# Longest Palindromic Subsequence
# Find the length of the longest subsequence that is a palindrome.
# A palindrome reads the same in s and in s reversed,
# so the answer is the LCS of s and its reverse.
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

    def longest_palindrome_subseq(self,s):

        rev = s[::-1]
        n = len(s)
        dp = {}
        return self.lcs(n-1,n-1,s,rev,dp)


if __name__ == "__main__":

    sol = Solution()
    s = "bbbab"
    print(sol.longest_palindrome_subseq(s))