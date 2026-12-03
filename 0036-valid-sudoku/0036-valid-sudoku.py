
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

        def rec(i, j):
            if i == 9:
                return True

            if j == 9:
                return rec(i + 1, 0)

            if board[i][j] == ".":
                return rec(i, j + 1)

            x = board[i][j]

            # Check column
            for m in range(9):
                if m != i and board[m][j] == x:
                    return False

            # Check row
            for n in range(9):
                if n != j and board[i][n] == x:
                    return False

            # Check 3x3 box
            start_row = (i // 3) * 3
            start_col = (j // 3) * 3

            for p in range(start_row, start_row + 3):
                for q in range(start_col, start_col + 3):
                    if (p != i or q != j) and board[p][q] == x:
                        return False

            return rec(i, j + 1)

        return rec(0, 0)
