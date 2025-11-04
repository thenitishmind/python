"""
Day 94: N-Queens
Program: Place n queens on n×n chessboard (backtracking)
"""

def solve_n_queens(n):
    result = []
    
    def is_safe(row, col, board):
        for i in range(row):
            if board[i] == col or abs(board[i] - col) == abs(i - row):
                return False
        return True
    
    def backtrack(row, board):
        if row == n:
            result.append(board[:])
            return
        
        for col in range(n):
            if is_safe(row, col, board):
                board.append(col)
                backtrack(row + 1, board)
                board.pop()
    
    backtrack(0, [])
    return result

if __name__ == "__main__":
    n = 4
    solutions = solve_n_queens(n)
    print(f"Number of solutions for {n}-queens: {len(solutions)}")

