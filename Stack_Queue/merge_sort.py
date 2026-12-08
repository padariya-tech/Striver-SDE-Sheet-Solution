class Solution:

    def merge(self, arr, low, mid, high):

        temp = []
        i = low          # pointer for left half  [low, mid]
        j = mid + 1      # pointer for right half [mid+1, high]

        # pick the smaller element from both halves
        while i <= mid and j <= high:
            if arr[i] <= arr[j]:
                temp.append(arr[i])
                i += 1
            else:
                temp.append(arr[j])
                j += 1

        # remaining elements of left half
        while i <= mid:
            temp.append(arr[i])
            i += 1

        # remaining elements of right half
        while j <= high:
            temp.append(arr[j])
            j += 1

        # copy back to original array
        for k in range(len(temp)):
            arr[low + k] = temp[k]

    def mergeSort(self, arr, low, high):

        # single element is already sorted
        if low >= high:
            return

        mid = (low + high) // 2

        self.mergeSort(arr, low, mid)
        self.mergeSort(arr, mid + 1, high)

        self.merge(arr, low, mid, high)


# TC: O(n log n) in best, average and worst case
# SC: O(n) temp array + O(log n) recursion stack


if __name__ == "__main__":

    arr = [9, 4, 7, 6, 3, 1, 5]

    sol = Solution()
    sol.mergeSort(arr, 0, len(arr) - 1)

    print(arr)
