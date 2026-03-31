class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1: return 1
        index = {}
        l = 0
        r = 0
        maxlen = 0
        while r < len(s):
            if s[r] in index:
                l = max(index[s[r]] + 1, l)
            index[s[r]] = r
            maxlen = max(r - l + 1, maxlen)
            r+=1

        return maxlen

