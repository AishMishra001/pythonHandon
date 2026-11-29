# 217. Contains Duplicate
# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.



# O(n)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        seen = set()

        for num in nums:
            if num in seen :
                return True
             
            seen.add(num)    
        return False        


# O ( n square ) - when we use .count() which end up failing for large arrays with Time Limit exceeded
