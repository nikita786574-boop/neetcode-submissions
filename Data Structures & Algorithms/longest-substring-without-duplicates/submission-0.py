class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        m = min(len(s), 1)
        l = len(s)
        while right < l - 1:
            right += 1
            if s[right] == s[right - 1]:
                left = right
            while s[right] in s[left: right] and left < right:
                left += 1
            
            m = max(m, right - left + 1)
        return m
            