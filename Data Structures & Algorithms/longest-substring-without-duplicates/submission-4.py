class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = l = 0
        window = set()

        for i in range(len(s)):
            while s[i] in window:
                window.remove(s[l])
                l += 1
            window.add(s[i])
            res = max(res, i - l + 1)
        return res