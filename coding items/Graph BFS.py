# 1. Snakes and Ladders
# You are given an n x n integer matrix board where the cells are labeled from 1 to n2 in a Boustrophedon style starting from the bottom left of the board (i.e. board[n - 1][0]) and alternating direction each row.
# You start on square 1 of the board. In each move, starting from square curr, do the following:
# Choose a destination square next with a label in the range [curr + 1, min(curr + 6, n2)].
# This choice simulates the result of a standard 6-sided die roll: i.e., there are always at most 6 destinations, regardless of the size of the board.
# If next has a snake or ladder, you must move to the destination of that snake or ladder. Otherwise, you move to next.
# The game ends when you reach the square n2.
# A board square on row r and column c has a snake or ladder if board[r][c] != -1. The destination of that snake or ladder is board[r][c]. Squares 1 and n2 are not the starting points of any snake or ladder.
# Note that you only take a snake or ladder at most once per dice roll. If the destination to a snake or ladder is the start of another snake or ladder, you do not follow the subsequent snake or ladder.
# For example, suppose the board is [[-1,4],[-1,3]], and on the first move, your destination square is 2. You follow the ladder to square 3, but do not follow the subsequent ladder to 4.
# Return the least number of dice rolls required to reach the square n2. If it is not possible to reach the square, return -1.
# Example 1: Input: board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]. Output: 4
# Explanation:  In the beginning, you start at square 1 (at row 5, column 0).
# You decide to move to square 2 and must take the ladder to square 15.
# You then decide to move to square 17 and must take the snake to square 13.
# You then decide to move to square 14 and must take the ladder to square 35.
# You then decide to move to square 36, ending the game.
# This is the lowest possible number of moves to reach the last square, so return 4.
# Example 2: Input: board = [[-1,-1],[-1,3]]. Output: 1


class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        target = n * n

        # 辅助函数：将格子编号num(1~n*n)转换成棋盘坐标(row,col)
        def get_pos(num: int) -> tuple[int, int]:
            r, c = divmod(num -1, n)
            row = n - 1 - r
            col = c if r % 2 == 0 else n - 1 - c
            # r_bottom = (num - 1) // n # 从底部算起第几行(0-indexed)
            # row = n - 1 - r_bottom # 转换成矩阵实际行号
            # col = (num - 1) % n # 列号(假设左->右)
            # if r_bottom % 2 == 1:
            #    col = n - 1 - col
            return row, col
        
        q = deque([(1, 0)]) # BFS初始化(当前格子编号，已掷骰子步数)
        count = set()
        while q:
            cur, steps = q.popleft()

            for dice in range(1, 7):
                nxt = cur + dice
                if nxt > target:
                    continue
                
                r, c = get_pos(nxt) # 获取nxt对应的棋盘坐标，检查是否有蛇或梯子
                if board[r][c] != -1: 
                    nxt = board[r][c] # 出发传送
            
                if nxt == target: # 如果到达终点，直接返回当前步数 +1
                    return steps + 1
            
                if nxt not in count: # 如果该落点没访问过，加入队列
                    count.add(nxt)
                    q.append((nxt, steps + 1))
        
        return -1 # 队列空了仍未到达终点



# 2. Minimum Genetic Mutation
# A gene string can be represented by an 8-character long string, with choices from 'A', 'C', 'G', and 'T'.
# Suppose we need to investigate a mutation from a gene string startGene to a gene string endGene where one mutation is defined as one single character changed in the gene string.
# For example, "AACCGGTT" --> "AACCGGTA" is one mutation.
# There is also a gene bank bank that records all the valid gene mutations. A gene must be in bank to make it a valid gene string.
# Given the two gene strings startGene and endGene and the gene bank bank, return the minimum number of mutations needed to mutate from startGene to endGene. If there is no such a mutation, return -1.
# Note that the starting point is assumed to be valid, so it might not be included in the bank.
# Example 1: Input: startGene = "AACCGGTT", endGene = "AACCGGTA", bank = ["AACCGGTA"]. Output: 1
# Example 2: Input: startGene = "AACCGGTT", endGene = "AAACGGTA", bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]. Output: 2


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        b_set = set(bank)
        if endGene not in b_set: 
            return -1
        
        q = deque([(startGene, 0)])
        v = {startGene}
        g = ['A', 'C', 'G', 'T']

        while q:
            cur, c =q.popleft()

            if cur == endGene:
                return c
            
            for i in range(len(cur)):
                for  ch in g:
                    if ch == cur[i]:
                        continue

                    n = cur[:i] + ch + cur[i+1:]
                    if n in b_set and n not in v:
                        v.add(n)
                        q.append((n, c + 1))

        return -1




# 3. Word Ladder
# A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that:
# Every adjacent pair of words differs by a single letter.
# Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList. sk == endWord
# Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.
# Example 1: Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]. Output: 5
# Explanation: One shortest transformation sequence is "hit" -> "hot" -> "dot" -> "dog" -> cog", which is 5 words long.
# Example 2: Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]. Output: 0
# Explanation: The endWord "cog" is not in wordList, therefore there is no valid transformation sequence.


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        
        w_set = set(wordList)
        if endWord not in w_set:
            return 0
        
        q = deque([(beginWord, 1)])
        v = {beginWord}

        while q:
            cur, c = q.popleft()

            if cur == endWord:
                return c
            
            for i in range(len(beginWord)):
                for ch in string.ascii_lowercase:
                    if ch == cur[i]:
                        continue

                    n = cur[:i] + ch + cur[i+1:]
                    if n in w_set and n not in v:
                        v.add(n)
                        q.append((n, c + 1))
        
        return 0
