class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rt = 0
        rb = len(matrix)-1
        cl = 0
        cr = len(matrix[0])-1
        targetrow = -1
        while rt <= rb:
            mr = (rt + rb) //2


            if target < matrix[mr][cl]:
                rb = mr - 1
            elif target > matrix[mr][cr]:
                rt = mr + 1
            else:
                targetrow = mr
                break
        if targetrow == -1:
            return False
        while cl <= cr:
            mc = (cl + cr) //2
            if target > matrix[targetrow][mc]:
                cl = mc + 1
            elif target < matrix[targetrow][mc]:
                cr = mc - 1
            else:
                return True
        
        return False
                