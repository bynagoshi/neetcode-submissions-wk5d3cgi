class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        square = defaultdict(set)
        for x in range(9):
            row = set()
            column = set()
            
            for i in range(9):
                if board[x][i] != ".":
                    if board[x][i] in row:
                        return False
                    else:
                        row.add(board[x][i])
                if board[i][x] != ".":
                    if board[i][x] in column:
                        return False
                    else:
                        column.add(board[i][x])
                if board[x][i] != ".":
                    if board[x][i] in square[(x//3,i//3)]:
                        return False
                    else:
                        square[(x//3,i//3)].add(board[x][i])
        return True