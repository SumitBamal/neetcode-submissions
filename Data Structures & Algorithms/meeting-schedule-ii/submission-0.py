"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intv= []
        for  i in intervals:
            intv.append((i.start,"i"))
            intv.append((i.end,"e"))
        stk =[]
        ans=0
        intv = sorted(intv)
        f =0
        for i in intv:
            if i[1]=="e":
                ans-=1
            else:
                ans+=1
            f = max(f,ans)
        return f

