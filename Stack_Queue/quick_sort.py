class Solution:

    def partition(self, arr, low, high):

        pivot = arr[low]   # first element as pivot
        i = low
        j = high

        while i < j:

            # move i till we find element greater than pivot
            while i <= high - 1 and arr[i] <= pivot:
                i += 1

            # move j till we find element smaller than or equal to pivot
            while j >= low + 1 and arr[j] > pivot:
                j -= 1

            if i < j:
                arr[i], arr[j] = arr[j], arr[i]

        # place pivot at its correct position
        arr[low], arr[j] = arr[j], arr[low]

        return j

    def quickSort(self, arr, low, high):

        if low >= high:
            return

        p_index = self.partition(arr, low, high)

        self.quickSort(arr, low, p_index - 1)
        self.quickSort(arr, p_index + 1, high)


# TC: Average O(n log n), Best O(n log n), Worst O(n^2) (already sorted array with first-element pivot)
# SC: Average O(log n) recursion stack, Worst O(n)


if __name__ == "__main__":

    arr = [4, 6, 2, 5, 7, 9, 1, 3]

    sol = Solution()
    sol.quickSort(arr, 0, len(arr) - 1)

    print(arr)
