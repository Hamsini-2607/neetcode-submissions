class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        phone = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
        result=[]
        if not digits:
            return[]
        def solve(index,curr):
            if len(digits)==len(curr):
                result.append(curr)
                return
            letters=phone[digits[index]]
            for letter in letters:
                solve(index+1,curr+letter)
        solve(0,"")
        return result
        
        