# Each child must have at least one candy.
# Children with a higher rating get more candies than their neighbors.
class Solution:
    def candy(self, arr):
        n = len(arr)
        sum = 1
        i = 1
        while i < n:

            if arr[i] == arr[i-1]:
                sum += 1
                i+=1
                continue

            peak = 1
            while i < n and arr[i] > arr[i-1]:
                peak += 1
                sum += peak
                i+= 1
            
            down = 1
            while i < n and arr[i] < arr[i-1]:
                sum += down
                i += 1
                down += 1

            if down > peak:
                sum += (down-peak)

        return sum

    # Approach 2: Two pass
    # left pass  -> satisfy left neighbour rule
    # right pass -> satisfy right neighbour rule
    # each child gets max of both
    # TC: O(n)  SC: O(n)
    def candyTwoPass(self, arr):

        n = len(arr)
        left = [1] * n
        right = [1] * n

        # left to right: higher than left neighbour -> one more than left
        for i in range(1, n):
            if arr[i] > arr[i-1]:
                left[i] = left[i-1] + 1

        # right to left: higher than right neighbour -> one more than right
        for i in range(n-2, -1, -1):
            if arr[i] > arr[i+1]:
                right[i] = right[i+1] + 1

        total = 0
        for i in range(n):
            total += max(left[i], right[i])

        return total

if __name__ == "__main__":

    arr = [2,1,1,1]
    sol = Solution()
    ans = sol.candy(arr)
    print("Approach 1 (slope):", ans)

    ans2 = sol.candyTwoPass(arr)
    print("Approach 2 (two pass):", ans2)

