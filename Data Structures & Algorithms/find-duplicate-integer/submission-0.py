class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        integers = set()
        for x in nums:
            if x in integers:
                return x
            integers.add(x)