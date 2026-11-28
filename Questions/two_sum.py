# 0(n power 2)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        for i in range(0,len(nums)):
            n1 = nums[i]
            for j in range(i+1 , len(nums)):
                sum = n1 + nums[j]
                if sum == target :
                    return (i,j) 
            


 # O(n)
 class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen[needed], i]
            seen[num] = i
        return []


   