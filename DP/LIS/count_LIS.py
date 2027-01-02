# Number of Longest Increasing Subsequences
# Count how many increasing subsequences have the longest length.
# State is (i, prev), and each state returns (length, count).
# Keep the longer choice. If both lengths are equal, add the counts.
#
# TC: O(n*n)
# SC: O(n*n) for dp + O(n) recursion stack

class Solution:

    def count_lis(self,i,prev,arr,dp):

        if i == len(arr):
            return (0,1)
        
        idx = (i,prev)
        if idx in dp:
            return dp[idx]
        
        skip_len,skip_count = self.count_lis(i+1,prev,arr,dp)

        pick_len,pick_count = 0,0
        if prev == -1 or arr[prev] < arr[i]:
            pick_len,pick_count = self.count_lis(i+1,i,arr,dp)
            pick_len += 1

        if pick_len > skip_len:
            dp[idx] = (pick_len,pick_count)
        elif skip_len > pick_len:
            dp[idx] = (skip_len,skip_count)
        else:
            dp[idx] = (pick_len,pick_count+skip_count)

        return dp[idx]

    def number_of_lis(self,arr):

        dp = {}
        length,count = self.count_lis(0,-1,arr,dp)
        return count

if __name__ == "__main__":

    sol = Solution()
    arr = [1,3,5,4,7]
    print(sol.number_of_lis(arr))