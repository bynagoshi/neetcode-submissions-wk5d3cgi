class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        if nums[r] > nums[l]:
            return nums[l]
        while l < r:
            m = (r + l) //2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m

        if l == r:
            return nums[l]