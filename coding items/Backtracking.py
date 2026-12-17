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
