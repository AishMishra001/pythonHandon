# 11. Container With Most Water

# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

# Find two lines that together with the x-axis form a container, such that the container contains the most water.

# Return the maximum amount of water a container can store.

# Notice that you may not slant the container.


# O ( n )  : 2 pointer sliding window approach 


class Solution:
    def maxArea(self, height: list[int]) -> int:

        l = 0   # 1 
        r = len(height) - 1  # 6
        area = 0 

        while l < r :
            area = max(area , (r-l)*min(height[l],height[r])) # 49

            if height[l]<height[r]: 
                l += 1 # 1 
            elif height[l]>height[r]:
                r -= 1 # 6
            else :
                l += 1 

        return area                
             


                 

