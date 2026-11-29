class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals, key = lambda x: x[0])
        res = [intervals[0]]

        for interval in intervals:
            curr = res[-1]
            if interval[0] <= curr[1]:
                #merge
                res[-1][1] = max(interval[1], curr[1])
            else:
                res.append(interval)

        return res