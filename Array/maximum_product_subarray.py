from typing import List

# Maximum Product Subarray (LeetCode 152)
# Find the contiguous subarray with the largest product.
#
# Why not plain Kadane (like max subarray sum)?
# -> a negative number flips signs: the SMALLEST product so far can become
#    the LARGEST after multiplying by a negative. So we can't just drop it.


class Solution:

    # Approach 1: Prefix & Suffix product (Striver)
    # Observations:
    #   - even count of negatives -> whole array product is max
    #   - odd count of negatives  -> answer is either the part BEFORE some
    #     negative (prefix) or the part AFTER it (suffix)
    #   - zero breaks the array   -> reset product to 1 after a zero
    # So the answer is always some prefix or some suffix of a zero-free segment.
    # TC: O(n)  SC: O(1)
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = 1
        suffix = 1
        ans = float('-inf')

        for i in range(n):
            # zero kills the product -> start fresh
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1

            prefix *= nums[i]            # product from left
            suffix *= nums[n - 1 - i]    # product from right

            ans = max(ans, prefix, suffix)

        return ans

    # Approach 2: Track max and min ending here (Kadane style)
    # At each index, the best product ending here comes from one of:
    #   - nums[i] alone (start fresh)
    #   - nums[i] * previous max (positive * positive)
    #   - nums[i] * previous min (negative * negative -> big positive)
    # TC: O(n)  SC: O(1)
    def maxProductKadane(self, nums: List[int]) -> int:
        cur_max = nums[0]   # largest product of subarray ending here
        cur_min = nums[0]   # smallest product of subarray ending here
        ans = nums[0]

        for i in range(1, len(nums)):
            x = nums[i]
            # use old cur_max in both, so compute together
            candidates = (x, x * cur_max, x * cur_min)
            cur_max = max(candidates)
            cur_min = min(candidates)

            ans = max(ans, cur_max)

        return ans


if __name__ == "__main__":

    # Example: nums = [2, 3, -2, 4]
    # Approach 1:
    # i=0: prefix=2           suffix=4            ans=4
    # i=1: prefix=6           suffix=-8           ans=6
    # i=2: prefix=-12         suffix=-24          ans=6
    # i=3: prefix=-48         suffix=-48          ans=6
    # answer = 6  ([2, 3])
    nums = [2, 3, -2, 4]
    sol = Solution()
    print("Approach 1 (prefix/suffix):", sol.maxProduct(nums))
    print("Approach 2 (max/min):", sol.maxProductKadane(nums))

    nums = [-2, 0, -1]
    print("Approach 1 (prefix/suffix):", sol.maxProduct(nums))   # 0
    print("Approach 2 (max/min):", sol.maxProductKadane(nums))   # 0
