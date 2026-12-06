"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals_list = []
        for interval in intervals:
            intervals_list.append((interval.start, interval.end))
        intervals_list.sort(key=lambda x: x[0])

        for i, (start, end) in enumerate(intervals_list):
            if i > 0 and start < intervals_list[i - 1][1]:
                return False
            
        
        return True