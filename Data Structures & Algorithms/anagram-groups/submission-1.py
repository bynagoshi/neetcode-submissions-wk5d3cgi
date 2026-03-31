class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = defaultdict(list)
        res = []
        for s in strs:
            count = [0]*26
            for x in s:
                count[ord(x) - ord('a')] += 1
            anagram[tuple(count)].append(s)
        for i in anagram.values():
            res.append(i)
        return res
