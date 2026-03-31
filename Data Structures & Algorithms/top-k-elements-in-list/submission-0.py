class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = [[] for i in range(len(nums) +1)]
        for x in nums:
            freq[x] = 1 + freq.get(x, 0)
        for n, c in freq.items():
            res[c].append(n)

        fin = []
        for i in range(len(res)-1, 0, -1):
            for n in res[i]:
                fin.append(n)
                if len(fin) ==k:
                    return fin
