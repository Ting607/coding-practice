# 1. Number of Islands
# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.
# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.
# Example 1: Input:
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]]
# grid = [["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]
# Output: 1
# Example 2: Input:
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]]
# grid = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
# Output: 3


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        c = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    c += 1
                    self.dfs(grid, i, j)
        
        return c

    def dfs(self, grid, i, j):
        m, n = len(grid), len(grid[0])
        if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == '0':
            return
        grid[i][j] = '0'
        self.dfs(grid, i + 1, j)
        self.dfs(grid, i - 1, j)
        self.dfs(grid, i, j + 1)
        self.dfs(grid, i, j - 1)
    


# 2. Surrounded Regions
# You are given an m x n matrix board containing letters 'X' and 'O', capture regions that are surrounded:
# Connect: A cell is connected to adjacent cells horizontally or vertically.
# Region: To form a region connect every 'O' cell.
# Surround: A region is surrounded if none of the 'O' cells in that region are on the edge of the board. Such regions are completely enclosed by 'X' cells.
# To capture a surrounded region, replace all 'O's with 'X's in-place within the original board. You do not need to return anything.
# Example 1: Input: board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]. Output: [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]. In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.
# Example 2: Input: board = [["X"]]. Output: [["X"]]


class Solution(object):
    def solve(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        o = 'O'
        m = len(board)
        n = len(board[0])
        if n < 3 or m < 3:
            return

        def dfs(i, j):

            board[i][j] = 'R'

            if i > 0 and board[i-1][j] == o:
                dfs(i - 1, j)
            if i < m-1 and board[i+1][j] == o:
                dfs(i + 1, j)
            if j > 0 and board[i][j-1] == o:
                dfs(i, j - 1)
            if j < n-1 and board[i][j+1] == o:
                dfs(i, j + 1)  

        for i in range(m):            
            if board[i][0] == o: dfs(i, 0)
            if board[i][n-1] == o: dfs(i, n - 1)
            
        for j in range(1, n-1):
            if board[0][j] == o: dfs(0, j)
            if board[m-1][j] == o: dfs(m - 1, j)
            
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'R': 
                    board[i][j] = o
                else: 
                    board[i][j] = 'X'
                    
