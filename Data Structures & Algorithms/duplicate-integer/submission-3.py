class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = Counter(nums)
        counts = [-s for s in count.values()]
        if not counts:
            return False
        heapq.heapify(counts)
        if heapq.heappop(counts) < -1:
            return True

        return False