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
                    


# 3. Clone Graph
# Given a reference of a node in a connected undirected graph.
# Return a deep copy (clone) of the graph.
# Each node in the graph contains a value (int) and a list (List[Node]) of its neighbors.
# class Node {
    public int val;
    public List<Node> neighbors;
}
# Test case format:
# For simplicity, each node's value is the same as the node's index (1-indexed). For example, the first node with val == 1, the second node with val == 2, and so on. The graph is represented in the test case using an adjacency list.
# An adjacency list is a collection of unordered lists used to represent a finite graph. Each list describes the set of neighbors of a node in the graph.
# The given node will always be the first node with val = 1. You must return the copy of the given node as a reference to the cloned graph.
# Example 1: Input: adjList = [[2,4],[1,3],[2,4],[1,3]]. Output: [[2,4],[1,3],[2,4],[1,3]]
# Explanation: There are 4 nodes in the graph.
# 1st node (val = 1)'s neighbors are 2nd node (val = 2) and 4th node (val = 4).
# 2nd node (val = 2)'s neighbors are 1st node (val = 1) and 3rd node (val = 3).
# 3rd node (val = 3)'s neighbors are 2nd node (val = 2) and 4th node (val = 4).
# 4th node (val = 4)'s neighbors are 1st node (val = 1) and 3rd node (val = 3).
# Example 2: Input: adjList = [[]]. Output: [[]]
# Explanation: Note that the input contains one empty list. The graph consists of only one node with val = 1 and it does not have any neighbors.
# Example 3: Input: adjList = []. Output: []
# Explanation: This an empty graph, it does not have any nodes.


"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
      
        # 方法一：BFS（广度优先搜索，层层推进）
        if not node: return node

        q, clones = deque([node]), {node.val: Node(node.val,[])}
        while q:
            cur = q.popleft()

            for n in cur.neighbors:
                if n.val not in clones:
                    clones[n.val] = Node(n.val, [])
                    q.append(n)

                clones[cur.val].neighbors.append(clones[n.val])
        
        return clones[node.val]

        # 方法二：DFS（深度优先搜索，递归一路到底）
        clone = {}

        def dfs(cur: Optional['Node']) -> Optional['Node']:

            if not cur:
                return cur
            
            if cur.val in clone:
                return clone[cur.val]
            
            clone[cur.val] = Node(cur.val, [])
            for neighbor in cur.neighbors:
                clone[cur.val].neighbors.append(dfs(neighbor))
            
            return clone[cur.val]
        
        return dfs(node)

        
