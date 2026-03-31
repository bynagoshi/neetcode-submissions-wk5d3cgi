class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        curmax = 0
        while r-l > 0:
            area = min(heights[l],heights[r])*(r-l)
            if area > curmax:
                curmax = area
            if heights[l] < heights[r]:
                l+=1
            elif heights[l] >= heights[r]:
                r-=1
        return curmax
                