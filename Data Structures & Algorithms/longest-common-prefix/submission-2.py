class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = strs[0]

        for word in strs[1:]:
            if not word:
                return ""
            for i in range(min(len(res), len(word))):
                if res[i] != word[i]:
                    res = res[:i]
                    break
                else:
                    res = res[:min(len(res), len(word))]
                if not res:
                    return ""
        return res