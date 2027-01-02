# Longest Common Substring
# Find the length of the longest continuous part present in both strings.
# State is (i, j): common substring ending exactly at s1[i] and s2[j].
# If letters match, take 1 + (i-1, j-1). Otherwise it breaks, so 0.
# It can end anywhere, so check all pairs and take the max.
#
# TC: O(n*m)
# SC: O(n*m) for dp

class Solution:
    def common_suffix(self,i,j,s1,s2,dp):

        if i == -1 or j == -1:
            return 0
        
        if s1[i] != s2[j]:
            return 0
        
        idx = (i,j)
        if idx in dp:
            return dp[idx]
        
        dp[idx] = 1 + self.common_suffix(i-1,j-1,s1,s2,dp)

        return dp[idx]
    
    def longest_common_substring(self,s1,s2):

        dp = {}
        ans = 0

        for i in range(len(s1)):
            for j in range(len(s2)):
                ans = max(ans,self.common_suffix(i,j,s1,s2,dp))

        return ans

if __name__ == "__main__":

    sol = Solution()
    s1 = "abcjklp"
    s2 = "acjkp"
    print(sol.longest_common_substring(s1,s2))