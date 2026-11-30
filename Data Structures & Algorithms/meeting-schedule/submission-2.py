"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # goal -> find if there are any overlapping intervals. if there are return false
        # if not return true
        if len(intervals) == 0:
            return True

        intervals = sorted(intervals, key = lambda x: x.start)
        accum = [intervals[0]]

        for i in range(1, len(intervals)):
            curr = intervals[i]
            latest = accum[-1]

            if curr.start < latest.end:
                return False 
            else:
                accum.append(curr)

        return True