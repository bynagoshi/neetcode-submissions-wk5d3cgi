class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curmin = 101
        curmax = 0
        tempprofit = 0
        for x in prices:
            if x < curmin:
                curmin = x
                curmax = 0
            if x > curmax:
                curmax = x
                tempprofit = max(curmax-curmin, tempprofit)
        return tempprofit