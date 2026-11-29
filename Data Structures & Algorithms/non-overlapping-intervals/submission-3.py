class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals)
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            curr = intervals[i]
            latest = res[-1]
            # check if the interval is overlapping.
            if curr[0] < latest[1]:
                if curr[1] < latest[1]:
                    res.pop()
                    res.append(curr)
            else:
                res.append(curr)


        return len(intervals) - len(res)