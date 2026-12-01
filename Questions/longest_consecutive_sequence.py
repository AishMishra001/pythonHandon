# 128. Longest Consecutive Sequence

# Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

# You must write an algorithm that runs in O(n) time


# O ( nlogn + n ) : 

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums.sort()
        ls = float("-inf")
        count = 0 
        longest = 0

        for num in nums:
            if num-1 == ls :
                count += 1 
                ls = num
            elif num!= ls:
                count = 1 
                ls = num
            longest = max(longest,count)
        return longest            


# O ( n ) : 

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longestStreak = 0

        for n in numSet:
            if (n - 1) not in numSet:
                currentNum = n
                currentStreak = 1

                while (currentNum + 1) in numSet:
                    currentNum += 1
                    currentStreak += 1

                longestStreak = max(longestStreak, currentStreak)

        return longestStreak   