class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t = 0
        b = len(matrix)-1
        l = 0
        r = len(matrix[0])-1
        while b >= t:
            m = t+((b-t)//2)
            if matrix[m][0] > target:
                b = m - 1
            elif matrix[m][-1] < target:
                t = m + 1
            else:
                break
        if not (t <= b):
            return False
        b = (t+b)//2
        while l <= r:
            m = l + ((r-l)//2)
            if matrix[b][m] > target:
                r = m - 1
            elif matrix[b][m] < target:
                l = m + 1
            else:
                return True
        return False