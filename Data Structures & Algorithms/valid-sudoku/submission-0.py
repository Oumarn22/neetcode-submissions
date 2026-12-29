class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_hm = collections.defaultdict(set)
        column_hm = collections.defaultdict(set)
        square_hm = collections.defaultdict(set)
        for row in range(9):
            for column in range(9):
                if board[row][column] == ".":
                    continue
                if (board[row][column] in row_hm[row] 
                    or board[row][column] in column_hm[column] 
                    or board[row][column] in square_hm[(row // 3, column // 3)]):
                    return False
                row_hm[row].add(board[row][column])
                column_hm[column].add(board[row][column])
                square_hm[(row // 3, column //3)].add(board[row][column])

        return True
                
               
        