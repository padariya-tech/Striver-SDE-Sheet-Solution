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