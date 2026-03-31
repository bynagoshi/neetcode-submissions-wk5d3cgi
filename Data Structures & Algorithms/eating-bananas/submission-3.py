class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minimum = 1
        maximum = max(piles)
        res = maximum

        def checkSpeed(mid):
            hours = 0
            for x in piles:
                hours += math.ceil(float(x)/mid)
            return hours

        while minimum <= maximum:
            mid = minimum + ((maximum-minimum)//2)
            if h >= checkSpeed(mid):
                res = mid
                maximum = mid - 1
                
            else:
                minimum = mid + 1
        return res
