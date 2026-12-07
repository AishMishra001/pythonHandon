# 3. Longest Substring Without Repeating Characters

# Given a string s, find the length of the longest substring without duplicate characters.

# Example 1:
# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.

# O ( n square )

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxi = 0 
        for i in range(0,len(s)):
            my_set = set()
            for j in range(i,len(s)):
                if s[j] in my_set:
                    break
                maxi = max(maxi,j-i+1)
                my_set.add(s[j])
        return maxi   


# O ( n ) : Sliding Window 2 pointers 

      