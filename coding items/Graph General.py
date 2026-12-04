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

        

# 4. Evaluate Division
# You are given an array of variable pairs equations and an array of real numbers values, where equations[i] = [Ai, Bi] and values[i] represent the equation Ai / Bi = values[i]. Each Ai or Bi is a string that represents a single variable.
# You are also given some queries, where queries[j] = [Cj, Dj] represents the jth query where you must find the answer for Cj / Dj = ?.
# Return the answers to all queries. If a single answer cannot be determined, return -1.0.
# Note: The input is always valid. You may assume that evaluating the queries will not result in division by zero and that there is no contradiction.
# Note: The variables that do not occur in the list of equations are undefined, so the answer cannot be determined for them.
# Example 1: Input: equations = [["a","b"],["b","c"]], values = [2.0,3.0], queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]. Output: [6.00000,0.50000,-1.00000,1.00000,-1.00000]
# Explanation:  Given: a / b = 2.0, b / c = 3.0  queries are: a / c = ?, b / a = ?, a / e = ?, a / a = ?, x / x = ?  return: [6.0, 0.5, -1.0, 1.0, -1.0 ] note: x is undefined => -1.0
# Example 2: Input: equations = [["a","b"],["b","c"],["bc","cd"]], values = [1.5,2.5,5.0], queries = [["a","c"],["c","b"],["bc","cd"],["cd","bc"]]. Output: [3.75000,0.40000,5.00000,0.20000]
# Example 3: Input: equations = [["a","b"]], values = [0.5], queries = [["a","b"],["b","a"],["a","c"],["x","y"]]. Output: [0.50000,2.00000,-1.00000,-1.00000]


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
      # 1. graph = defaultdict(dict)
	    # • 普通字典的问题：如果你直接写 graph = {}，接着执行 graph['a']['b'] = 2.0，当 'a' 还没在 graph 里时，Python 会报错 KeyError: 'a'。
	    # • defaultdict(dict) 的作用：它表示“当访问一个不存在的外层键时，自动帮我创建一个空字典 {} 作为默认值”。这样就可以直接写 graph[a][b] = val，无需先判断 if a not in graph:。
	    # • 结构示例：最终生成的 graph 长这样：{'a': {'b': 2.0}, 'b': {'a': 0.5, 'c': 3.0}, 'c': {'b': 0.333...}}。

        g = defaultdict(dict) # 构建带权有向图， g[起点][终点] = 权重
        for (a, b), val in zip(equations, values):
            g[a][b] = val     # a/b
            g[b][a] = 1.0/val # b/a

        # 方法一：定义bfs函数， 计算start/end 的结果
        def bfs(start: str, end: str) -> float: 
            if start not in g or end not in g:
                return -1.0   # 如果变量没在等式中出现， 返回-1.0
            if start == end:
                return 1.0    # 如果起点等于终点，返回1.0

            q = deque([(start, 1.0)]) # 队列存储：（当前节点，从start到当前节点的累乘结果）
            c = {start}   # 记录已访问节点，防止环路死循环

            while q:
                cur, cur_p = q.popleft()

                if cur == end:  # 到达目标节点，返回累乘商
                    return cur_p
                
                for neighbor, weight in g[cur].items(): # 遍历当前节点的所有邻居及对应权重
                    if neighbor not in c:
                        c.add(neighbor)
                        q.append((neighbor, cur_p * weight))
                
            return -1.0 # 遍历完所有连通节点仍未找到end， 说明无法推导出结果

        
        return [bfs(x,y) for x,y in queries] # 对每个查询执行bfs并收集结果
      

       # 方法二：定义dfs函数
        def dfs(cur: str, target: str, c: set) -> float:
            if cur not in g or target not in g:
                return -1.0
            if cur == target:
                return 1.0
            
            c.add(cur)
            for neighbor, weight in g[cur].items():
                if neighbor not in c:
                    res = dfs(neighbor, target, c)
                    if res != -1.0:
                        return weight * res
            
            return -1.0

        return [dfs(x, y, set()) for x, y in queries]
        


# 5. Course Schedule
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return true if you can finish all courses. Otherwise, return false.
# Example 1: Input: numCourses = 2, prerequisites = [[1,0]. Output: true
# Explanation: There are a total of 2 courses to take.  To take course 1 you should have finished course 0. So it is possible.
# Example 2: Input: numCourses = 2, prerequisites = [[1,0],[0,1]]. Output: false
# Explanation: There are a total of 2 courses to take.  To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        # 初始化入度数组和邻接表
        in_degree = [0] * numCourses # 记录每门课的入度（前置课程数量）
        g = [[] for _ in range(numCourses)] # g[b]存放修完b后能解锁的课程
        
        # 2 建图：prerequisites 中[course, pre] 表示修course 前必须先修pre
        for course, pre in prerequisites:
            g[pre].append(course) # 边：pre -> course
            in_degree[course] += 1 # course 的前置依赖+1
        
        # 将所有入度为0的课程（无需前置课）加入队列
        q = deque([i for i in range(numCourses) if in_degree[i] == 0])

        learned_c = 0 # 记录已成功修完的课程数量

        # 开始BFS拓扑排序
        while q:
            cur = q.popleft()
            learned_c += 1

            # 遍历修完cur后可以解锁的后续课程
            for next_course in g[cur]:
                in_degree[next_course] -= 1 # 前置要求减少1个
                # 如果该后续课程的所有前置要求都已满足，加入队列
                if in_degree[next_course] == 0:
                    q.append(next_course)
        
        return learned_c == numCourses # 判断是否修完了所有的课程



# 6. Course Schedule II
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible to finish all courses, return an empty array.
# Example 1: Input: numCourses = 2, prerequisites = [[1,0]]. Output: [0,1]
# Explanation: There are a total of 2 courses to take. To take course 1 you should have finished course 0. So the correct course order is [0,1].
# Example 2: Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]. Output: [0,2,1,3]
# Explanation: There are a total of 4 courses to take. To take course 3 you should have finished both courses 1 and 2. Both courses 1 and 2 should be taken after you finished course 0. So one correct course order is [0,1,2,3]. Another correct ordering is [0,2,1,3].
# Example 3: Input: numCourses = 1, prerequisites = []. Output: [0]


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        if not prerequisites:
            return [i for i in range(numCourses - 1,-1, -1)]
        
        in_degree = [0] * numCourses
        g = [[] for _ in range(numCourses)]

        for course, pre in prerequisites:
            g[pre].append(course)
            in_degree[course] += 1

        q = deque([i for i in range(numCourses) if in_degree[i] == 0])

        order = []

        while q:
            cur = q.popleft()
            order.append(cur)

            for next_course in g[cur]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    q.append(next_course)
            
        
        return order if len(order) == numCourses else []

		
