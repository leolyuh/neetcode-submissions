class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        letters = {}
        l = 0

        for r, ch in enumerate(s):
            if ch in letters and letters[ch] >= l:
                l = letters[ch] + 1
            letters[ch] = r
            res = max(res, r - l + 1)
        
        return res
            





                