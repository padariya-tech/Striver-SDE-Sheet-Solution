class Solution:
    def previous_smaller_equal_element(self, arr):
        # index of previous element <= arr[i], else -1
        # (<= on one side and < on the other avoids double counting duplicates)
        n = len(arr)
        ans = [-1] * n
        st = []  # stores indices
        for i in range(n):
            while st and arr[st[-1]] > arr[i]:
                st.pop()
            if st:
                ans[i] = st[-1]
            st.append(i)
        return ans

    def next_smaller_element(self, arr):
        # index of next element < arr[i], else n
        n = len(arr)
        ans = [n] * n
        st = []  # stores indices
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()
            if st:
                ans[i] = st[-1]
            st.append(i)
        return ans

    def sum_subarray_mins(self, arr):
        MOD = 10**9 + 7
        psee = self.previous_smaller_equal_element(arr)
        nse = self.next_smaller_element(arr)
        total = 0
        for i in range(len(arr)):
            left = i - psee[i]    # choices for start of subarray
            right = nse[i] - i    # choices for end of subarray
            total = (total + left * right * arr[i]) % MOD
        return total


if __name__ == "__main__":
    sol = Solution()
    print(sol.sum_subarray_mins([1, 1]))          # 3
    print(sol.sum_subarray_mins([3, 1, 2, 4]))    # 17
    print(sol.sum_subarray_mins([11, 81, 94, 43, 3]))  # 444
