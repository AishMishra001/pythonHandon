# 56. Merge Intervals

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort(key = lambda x : x [0])

        merge = [] # [[1,3]]

        for start,end in intervals : 
            if not merge or merge[-1][1]<start:
                merge.append([start,end])
            else :
                merge[-1][1] = max(merge[-1][1],end)    
        
        return merge