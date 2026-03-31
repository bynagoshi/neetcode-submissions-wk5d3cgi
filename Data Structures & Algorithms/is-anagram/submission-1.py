class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        scount = Counter(s)
        tcount = Counter(t)
        if len(scount) != len(tcount):
            
            return False
        for x in scount:
            if scount[x] != tcount[x]:
                return False
            
        return True
