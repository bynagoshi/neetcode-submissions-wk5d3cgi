class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
       
        while True:
            m = (l+r)//2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                if r == m:
                    if nums[r] == target:
                        return r
                    else:
                        return -1
                r = m
            elif l == m:
                if nums[r] == target:
                    return r
                else:
                    return -1
            else:
                l = m
        