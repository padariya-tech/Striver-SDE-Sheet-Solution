from typing import List
class Solution:
    # Example: nums = [3, 5, 4, 3, 2, 1]  ->  answer = [4, 1, 2, 3, 3, 5]
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)

        # Step 1: find breakpoint -> first i from right where nums[i] < nums[i+1]
        # 2>=1, 3>=2, 4>=3, 5>=4 -> keep moving left
        # 3 < 5 -> stop, i = 0 (value 3)
        # [ 3 | 5 4 3 2 1 ]  right side is decreasing (already largest)
        i = n-2
        while i >=0 and nums[i] >= nums[i+1]:
            i -= 1

        # Step 2: from right, find first element greater than nums[i] and swap
        # 1<=3, 2<=3, 3<=3 -> skip  (>= skips duplicate 3)
        # 4 > 3 -> j = 2
        # swap -> [ 4 | 5 3 3 2 1 ]
        if i >= 0:
            j = n-1
            while nums[i] >= nums[j]:
                j -= 1
            nums[i],nums[j] = nums[j],nums[i]

        # Step 3: reverse right side to make it smallest (increasing)
        # [ 4 | 5 3 3 2 1 ] -> [ 4 | 1 2 3 3 5 ]
        # if no breakpoint (i = -1), e.g. [3,2,1] -> whole array reversed -> [1,2,3]
        nums[i+1:] = reversed(nums[i+1:])
        return nums
    

if __name__ == "__main__":
    nums=[3,5,4,3,2,1]
    solution = Solution()
    answer = solution.nextPermutation(nums)
    print(answer)
