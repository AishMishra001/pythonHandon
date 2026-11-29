# 49. Group Anagrams
# Given an array of strings strs, group the anagrams together. You can return the answer in any order.

# O ( n klogk )

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
       # strs = ["eat","tea","tan","ate","nat","bat"] 
        d = {}

        for str in strs : 
            key=''.join(sorted(str)) # key = abt
            if key not in d:
                d[key] = [] # d = {"aet":[],"ant":[] , "abt":[]}
                # print(key) # aet , ant , aet , abt

            d[key].append(str) # d = {"aet":["eat","tea","ate"],"ant":["tan","nat"],"abt":["bat"]}

        return list(d.values())