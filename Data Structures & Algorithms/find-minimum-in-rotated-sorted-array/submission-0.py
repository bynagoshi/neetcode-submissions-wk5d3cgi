class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] < nums[-1]:
            return nums[0]
        l = 0
        r = len(nums)-1
        
        while l <= r:
            m = (r + l) // 2
            print(str(l) + ", " + str(m) + ", " + str(r))
            if nums[m] > nums[r]:
                l = m + 1
            elif nums[m] < nums[r]:
                r = m
            else:
                break
        return nums[m]
