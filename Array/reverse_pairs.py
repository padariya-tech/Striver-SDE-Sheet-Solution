from typing import List

# Reverse Pairs (LeetCode 493)
# Count pairs (i, j) such that i < j and nums[i] > 2 * nums[j]
#
# Idea: same as count inversions, using merge sort.
# Difference: the condition nums[i] > 2 * nums[j] is NOT the same as the
# sorting condition nums[i] > nums[j], so we cannot count while merging.
# -> First COUNT pairs (separate loop), then MERGE normally.
#
# TC: O(n log n)  -> log n levels, each level does O(n) counting + O(n) merging
# SC: O(n)        -> temp list in merge + O(log n) recursion stack


class Solution:

    def countPairs(self, start, mid, end, nums):
        # left half [start .. mid] and right half [mid+1 .. end] are both sorted
        count = 0
        j = mid + 1

        for i in range(start, mid + 1):
            # move j while nums[i] > 2 * nums[j]
            # j never moves back: left is sorted, so if nums[i] > 2 * nums[j],
            # every later nums[i] (bigger or equal) also satisfies it
            while j <= end and nums[i] > 2 * nums[j]:
                j += 1

            # nums[mid+1 .. j-1] all form a reverse pair with nums[i]
            count += (j - (mid + 1))

        return count

    def merge(self, start, mid, end, nums):
        # standard merge of two sorted halves
        ans = []
        i = start
        j = mid + 1

        while i <= mid and j <= end:
            if nums[i] <= nums[j]:
                ans.append(nums[i])
                i += 1
            else:
                ans.append(nums[j])
                j += 1

        while i <= mid:
            ans.append(nums[i])
            i += 1

        while j <= end:
            ans.append(nums[j])
            j += 1

        nums[start:end + 1] = ans

    def mergeSort(self, start, end, nums):
        count = 0
        if start < end:
            mid = (start + end) // 2

            count += self.mergeSort(start, mid, nums)       # pairs inside left
            count += self.mergeSort(mid + 1, end, nums)     # pairs inside right
            count += self.countPairs(start, mid, end, nums) # pairs across halves
            self.merge(start, mid, end, nums)               # sort for parent level

        return count

    def reversePairs(self, nums: List[int]) -> int:
        return self.mergeSort(0, len(nums) - 1, nums)


if __name__ == "__main__":

    # Example: nums = [1, 3, 2, 3, 1]
    # reverse pairs: (3, 1) at index (1, 4) -> 3 > 2*1
    #                (3, 1) at index (3, 4) -> 3 > 2*1
    # answer = 2
    #
    # Final level: left = [1, 3, 2] -> sorted [1, 2, 3]
    #              right = [3, 1]   -> sorted [1, 3]  (pair (3,1) counted here: +1)
    # countPairs on left = [1, 2, 3], right = [1, 3]:
    # left val 1: 1 > 2*1? no             -> j stays -> +0
    # left val 2: 2 > 2*1? no             -> j stays -> +0
    # left val 3: 3 > 2*1? yes, j moves   -> 3 > 2*3? no -> +1
    # total = 1 (inside right) + 1 (across halves) = 2
    nums = [1, 3, 2, 3, 1]
    sol = Solution()
    answer = sol.reversePairs(nums)
    print(answer)
