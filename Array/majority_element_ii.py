from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)

        ele1 = ele2 = None
        c1 = c2 = 0
        for num in nums:
            # same order as majority element 1: count == 0 check first
            # extra "num != ele2" guard so both slots never hold the same number
            if c1 == 0 and num != ele2:
                ele1 = num
                c1 = 1
            elif c2 == 0 and num != ele1:
                ele2 = num
                c2 = 1
            elif num == ele1:
                c1 += 1
            elif num == ele2:
                c2 += 1
            else:
                c1 -= 1
                c2 -= 1

        # verify: reset counts, then count actual occurrences
        ans = []
        c1 = c2 = 0
        for i in range(n):
            if nums[i] == ele1:
                c1 += 1
            if nums[i] == ele2:
                c2 += 1

        if c1 > (n // 3):
            ans.append(ele1)
        if c2 > (n // 3):
            ans.append(ele2)

        return ans
    
if __name__ == "__main__":

    nums = [1,2,2,2,1,1,4,4,4,4,4,4,4]
    solution = Solution()
    answer = solution.majorityElement(nums)
    print(answer)