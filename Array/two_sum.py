class Solution(object):
    def twoSum(self, nums, target):
        mapp = {}
        for i in range(len(nums)):
            remaining = target - nums[i]
            if remaining in mapp:              # only earlier elements are in the map
                return [mapp[remaining], i]
            mapp[nums[i]] = i                  # add after checking
        return [-1, -1]

if __name__ == "__main__":
    nums = [2,7,11,15]
    target = 9
    solution = Solution()
    answer = solution.twoSum(nums,target)
    print(answer)