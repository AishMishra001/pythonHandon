# 560. Subarray Sum Equals K

# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

# A subarray is a contiguous non-empty sequence of elements within an array.

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0 
        n = len(nums) # 3 
        for i in range(n): # 0 - 2 
            total = 0 
            for j in range(i,n): #
                total = total + nums[j]
                if total == k:
                    count += 1 
        return count        


# Prefix sum + hash map approach ( time complexity : O ( n ) )


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int: 
        count = 0
        mp = {0 : 1}
        ps = 0
        
        for num in nums :    # [1,1,1]
            ps = ps + num
            if ps - k in mp:
                count = count + mp[ps-k] # 1 
            mp[ps] = mp.get(ps,0) + 1  # { 1 , 1} ( 2 , 1 )
        
        return count 