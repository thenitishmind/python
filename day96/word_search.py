"""
Day 96: Word Search
Program: Find word in 2D board using backtracking
"""

def exist(board, word):
    def dfs(row, col, index):
        if index == len(word):
            return True
        
        if (row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or
            board[row][col] != word[index]):
            return False
        
        temp = board[row][col]
        board[row][col] = '#'
        
        found = (dfs(row + 1, col, index + 1) or
                dfs(row - 1, col, index + 1) or
                dfs(row, col + 1, index + 1) or
                dfs(row, col - 1, index + 1))
        
        board[row][col] = temp
        return found
    
    for i in range(len(board)):
        for j in range(len(board[0])):
            if dfs(i, j, 0):
                return True
    
    return False

if __name__ == "__main__":
    board = [['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]
    word = "ABCCED"
    print(f"Word exists: {exist(board, word)}")

