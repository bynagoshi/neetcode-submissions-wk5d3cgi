class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        rotated = [list(row) for row in zip(*reversed(boxGrid))]
        for x in range(len(rotated[0])):
            free = 0
            for y in range(len(rotated)-1, -1, -1):
                if rotated[y][x] == '.':
                    free += 1
                elif rotated[y][x] == '*':
                    free = 0
                else:
                    if free > 0:
                        rotated[y+free][x] = '#'
                        rotated[y][x] = '.'
        return rotated 
            