class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        left = 0
        subset = set()

        for right in range(len(s)):
            # remove elements from the left of sub until the dup is removed 
            # from the substring set
            while s[right] in subset:
                subset.remove(s[left])
                left += 1
            subset.add(s[right])
            # update the result with the longest sub length by subtracting 
            # the removed left elements from the current subset size
            res = max(res, right - left + 1)
        return res