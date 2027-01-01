# Longest String Chain
# Each next word must be the previous word with exactly one letter inserted.
# Sort by length, then it is LIS with a different condition.
# State is (i, prev), where prev is the index of the last picked word.
#
# TC: O(n*n*L), L = maximum word length
# SC: O(n*n) for dp + O(n) recursion stack

class Solution:

    def is_predecessor(self,small,big):

        if len(big) != len(small) + 1:
            return False
        
        j = 0
        for ch in big:
            if j < len(small) and small[j] == ch:
                j += 1

        return j == len(small)

    def helper(self,i,prev,words,dp):

        if i == len(words):
            return 0
        
        idx = (i,prev)
        if idx in dp:
            return dp[idx]
        
        not_pick = self.helper(i+1,prev,words,dp)
        pick = 0
        if prev == -1 or self.is_predecessor(words[prev],words[i]):
            pick = 1 + self.helper(i+1,i,words,dp)

        dp[idx] = max(pick,not_pick)
        return dp[idx]

    def longest_string_chain(self,words):

        words = sorted(words,key=len)
        dp = {}
        return self.helper(0,-1,words,dp)


if __name__ == "__main__":

    sol = Solution()
    words = ["a","b","ba","bca","bda","bdca"]
    print(sol.longest_string_chain(words))