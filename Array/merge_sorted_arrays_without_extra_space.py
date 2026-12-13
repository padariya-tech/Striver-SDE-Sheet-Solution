from typing import List

# Merge Two Sorted Arrays Without Extra Space
# arr1 (size n) and arr2 (size m) are sorted.
# Rearrange IN PLACE so that:
#   arr1 = smallest n elements (sorted)
#   arr2 = remaining m elements (sorted)
#
# Example: arr1 = [1, 4, 8, 10], arr2 = [2, 3, 9]
#      ->  arr1 = [1, 2, 3, 4],  arr2 = [8, 9, 10]


class Solution:

    # Approach 1: Swap from the boundary + sort both
    # Compare largest of arr1 (moving left) with smallest of arr2 (moving right).
    # If arr1's element is bigger, it belongs in arr2 -> swap.
    # Once arr1[left] <= arr2[right], everything is in the correct array
    # (left side only gets smaller, right side only gets bigger).
    # After swaps, each array has the right ELEMENTS but maybe not in order -> sort.
    # TC: O(min(n, m)) + O(n log n) + O(m log m)
    # SC: O(1)
    def merge(self, arr1: List[int], arr2: List[int]) -> None:
        n = len(arr1)
        m = len(arr2)
        left = n - 1     # largest of arr1
        right = 0        # smallest of arr2

        while left >= 0 and right < m:
            if arr1[left] > arr2[right]:
                arr1[left], arr2[right] = arr2[right], arr1[left]
                left -= 1
                right += 1
            else:
                break    # rest is already in the correct array

        arr1.sort()
        arr2.sort()

    # Approach 2: Gap method (Shell sort idea)
    # Treat arr1 + arr2 as ONE virtual array of size n + m.
    # Start gap = ceil((n + m) / 2); compare elements 'gap' apart and swap
    # if out of order. Halve the gap (ceil) each round until gap 1 is done.
    # TC: O((n + m) * log(n + m))   SC: O(1)
    def swapIfGreater(self, arr1, arr2, i, j):
        # i, j are positions in the virtual array [arr1 | arr2]
        n = len(arr1)
        # pick the real array + index for each position
        a, ai = (arr1, i) if i < n else (arr2, i - n)
        b, bj = (arr1, j) if j < n else (arr2, j - n)
        if a[ai] > b[bj]:
            a[ai], b[bj] = b[bj], a[ai]

    def mergeGap(self, arr1: List[int], arr2: List[int]) -> None:
        n = len(arr1)
        m = len(arr2)
        total = n + m
        gap = (total + 1) // 2      # ceil(total / 2)

        while gap > 0:
            left = 0
            right = left + gap
            while right < total:
                self.swapIfGreater(arr1, arr2, left, right)
                left += 1
                right += 1

            if gap == 1:            # gap 1 round done -> fully sorted
                break
            gap = (gap + 1) // 2    # ceil(gap / 2)


if __name__ == "__main__":

    # Approach 1 dry run: arr1 = [1, 4, 8, 10], arr2 = [2, 3, 9]
    # left=10, right=2  -> 10 > 2  swap -> arr1=[1,4,8,2]  arr2=[10,3,9]
    # left=8,  right=3  -> 8 > 3   swap -> arr1=[1,4,3,2]  arr2=[10,8,9]
    # left=4,  right=9  -> 4 <= 9  stop
    # sort both -> arr1=[1,2,3,4]  arr2=[8,9,10]
    sol = Solution()

    arr1 = [1, 4, 8, 10]
    arr2 = [2, 3, 9]
    sol.merge(arr1, arr2)
    print("Approach 1:", arr1, arr2)

    # Approach 2 gaps for total = 7: 4 -> 2 -> 1
    arr1 = [1, 4, 8, 10]
    arr2 = [2, 3, 9]
    sol.mergeGap(arr1, arr2)
    print("Approach 2:", arr1, arr2)
