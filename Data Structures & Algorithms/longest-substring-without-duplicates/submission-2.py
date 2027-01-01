class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        CharSet = set()
        left = 0 
        res = 0
        for r in range(len(s)):
            while s[r] in CharSet:
                CharSet.remove(s[left])
                left += 1
            CharSet.add(s[r])
            res = max(res, r - left + 1 )
        return res
            