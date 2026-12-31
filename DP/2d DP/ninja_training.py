# Ninja's Training
# Each day do one of 3 activities, but not the same one on two days in a row.
# Find the maximum total points.
# State is (day, last), where last is the activity not allowed (3 = no limit).
#
# TC: O(n*4*3) = O(n)
# SC: O(n*4) for dp + O(n) recursion stack

class Solution:
    def ninja_training(self,day,last,arr,dp):

        if day < 0:
            return 0
        
        if (day,last) in dp:
            return dp[(day,last)]
        
        ans = 0
        for task in range(3):
            if task != last:
                points = arr[day][task] + self.ninja_training(day-1,task,arr,dp)
                ans = max(ans,points)

        dp[(day,last)] = ans
        return ans

if __name__ == "__main__":

    sol = Solution()
    arr = [[10,40,70],[20,50,80],[30,60,90]]
    dp = {}
    n = len(arr)
    ans = sol.ninja_training(n-1,3,arr,dp)
    print(ans)