class Solution:
    def insertInterval(self, intervals, newInterval):

        intervals.append(newInterval)

        # Sort based on start time
        intervals.sort(key=lambda x: x[0])

        ans = [intervals[0].copy()]

        for i in range(1, len(intervals)):

            curr_start = intervals[i][0]
            curr_end = intervals[i][1]

            # Overlapping
            if curr_start <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], curr_end)

            # Non-overlapping
            else:
                ans.append(intervals[i].copy())

        return ans

    # Approach 2: Three-phase linear scan (optimal)
    # intervals are already sorted and non-overlapping, so no sort needed
    # TC: O(n)  SC: O(n) for output
    def insertIntervalOptimal(self, intervals, newInterval):

        ans = []
        i = 0
        n = len(intervals)
        start, end = newInterval

        # 1. intervals completely LEFT of newInterval (end before new starts)
        while i < n and intervals[i][1] < start:
            ans.append(intervals[i])
            i += 1

        # 2. overlapping intervals -> merge into newInterval
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        ans.append([start, end])

        # 3. intervals completely RIGHT of newInterval
        while i < n:
            ans.append(intervals[i])
            i += 1

        return ans


if __name__ == "__main__":

    intervals = [[1, 3], [4, 5], [6, 7], [8, 10]]
    newInterval = [5, 6]

    sol = Solution()

    # Approach 2 first, since Approach 1 appends to the input list
    ans2 = sol.insertIntervalOptimal(intervals, newInterval)
    print("Approach 2:", ans2)

    ans = sol.insertInterval(intervals, newInterval)
    print("Approach 1:", ans)