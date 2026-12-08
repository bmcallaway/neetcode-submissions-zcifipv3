"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) < 2:
            return True
        def checkOverlap(i1, i2):
            a, b = i1 
            c, d = i2 

            if c >= b or d <= a:
                print("Overlap dawg")
                return False
            else: return True


        intervals.sort(key=lambda interval: interval.start)

        for i in range(len(intervals) -1):
            if checkOverlap((intervals[i].start, intervals[i].end), (intervals[i + 1].start, intervals[i+1].end)):
                return False

        return True