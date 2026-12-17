# 1. Letter Combinations of a Phone Number
# Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.
# A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.
# Example 1: Input: digits = "23". Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
# Example 2: Input: digits = "2". Output: ["a","b","c"]

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        
        phone = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}

        def dfs(idx, comb):
            if idx == len(digits):
                res.append(comb[:])
                return 
            
            for i in phone[digits[idx]]:
                dfs(idx + 1, comb + i)
        
        res = []
        dfs(0, '')

        return res



# 2. Combinations
# Given two integers n and k, return all possible combinations of k numbers chosen from the range [1, n].
# You may return the answer in any order.
# Example 1: Input: n = 4, k = 2. Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
# Explanation: There are 4 choose 2 = 6 total combinations. Note that combinations are unordered, i.e., [1,2] and [2,1] are considered to be the same combination.
# Example 2: Input: n = 1, k = 1. Output: [[1]]
# Explanation: There is 1 choose 1 = 1 total combination.

class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        comb = []

        def dfs(idx):
            if len(comb) == k:
                res.append(comb[:])
                return 

            for i in range(idx, n - ( k - len(comb)) + 1 + 1):
                comb.append(i)
                dfs(i + 1)
                comb.pop()
            
        dfs(1)
        return res
