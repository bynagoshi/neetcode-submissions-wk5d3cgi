class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        distinct = set()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1, len(nums)):
                    cursum = nums[i] + nums[j] + nums[k]
                    if cursum == 0:
                        distinct.add(tuple(sorted((nums[i],nums[j],nums[k]))))
        return[list(t) for t in distinct]