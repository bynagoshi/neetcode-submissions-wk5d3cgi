class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        if nums[l] == target:
            return l
        elif nums[r] == target:
            return r

        while l <= r:
            m = (l+r)//2
            if nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                if nums[(l+m)//2] > target:
                    l = m + 1
                else:
                    r = m - 1
            else:
                return m
        return -1
                
