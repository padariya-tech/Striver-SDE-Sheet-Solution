class Solution:
    # Longest subarray with sum k (works with negative numbers too)
    # Prefix sum + hashmap
    # TC: O(n)  SC: O(n)
    def longestSubarrayWithSumK(self, nums, k):
        n = len(nums)
        mapp = {0: -1}   # prefix sum 0 before index 0 (handles subarray starting at 0)
        summ = 0
        ans = 0
        for i in range(n):
            summ += nums[i]

            # earlier prefix = summ - k  ->  subarray after it has sum k
            if summ - k in mapp:
                ans = max(ans, i - mapp[summ - k])

            # store only FIRST occurrence -> gives longest length
            if summ not in mapp:
                mapp[summ] = i
        return ans

    # Approach 2: Two pointers / sliding window (ONLY positives and zeros)
    # Window [l .. r]: expand r, shrink l while sum > k
    # Works because with no negatives:
    #   adding element  -> sum increases (or same)
    #   removing element -> sum decreases (or same)
    # TC: O(n)  -> r moves n times, l moves at most n times in total
    # SC: O(1)
    def longestSubarrayPositive(self, nums, k):
        n = len(nums)
        l = 0
        summ = 0
        ans = 0
        for r in range(n):
            summ += nums[r]               # expand window

            while l <= r and summ > k:    # too big -> shrink from left
                summ -= nums[l]
                l += 1

            if summ == k:
                ans = max(ans, r - l + 1)
        return ans


if __name__ == "__main__":

    # Example: nums = [1, 2, 3, 1, 1, 1, 1], k = 3
    # i=0 summ=1  summ-k=-2 not in map            map={0:-1,1:0}
    # i=1 summ=3  summ-k=0  in map(-1) -> len 2   map={...,3:1}
    # i=2 summ=6  summ-k=3  in map(1)  -> len 1   map={...,6:2}
    # i=3 summ=7  summ-k=4  not in map            map={...,7:3}
    # i=4 summ=8  summ-k=5  not in map            map={...,8:4}
    # i=5 summ=9  summ-k=6  in map(2)  -> len 3   map={...,9:5}
    # i=6 summ=10 summ-k=7  in map(3)  -> len 3
    # answer = 3  ([1, 1, 1])
    nums = [1, 2, 3, 1, 1, 1, 1]
    k = 3
    sol = Solution()
    answer = sol.longestSubarrayWithSumK(nums, k)
    print("Approach 1 (hashmap):", answer)

    # Approach 2 dry run: nums = [1, 2, 3, 1, 1, 1, 1], k = 3
    # r=0 [1]            sum=1
    # r=1 [1,2]          sum=3 == k  -> len 2
    # r=2 [1,2,3]        sum=6 > k   -> shrink -> [3] sum=3 -> len 1
    # r=3 [3,1]          sum=4 > k   -> shrink -> [1] sum=1
    # r=4 [1,1]          sum=2
    # r=5 [1,1,1]        sum=3 == k  -> len 3
    # r=6 [1,1,1,1]      sum=4 > k   -> shrink -> [1,1,1] sum=3 -> len 3
    # answer = 3
    answer2 = sol.longestSubarrayPositive(nums, k)
    print("Approach 2 (two pointers):", answer2)
