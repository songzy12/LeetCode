# https://leetcode.com/problems/letter-combinations-of-a-phone-number/description/


class Solution:

    def __init__(self):
        self.m = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

    def letterCombinations(self, digits):
        if len(digits) == 1:
            return list(self.m[digits[0]])

        ans = []
        for s in self.m[digits[0]]:
            for t in self.letterCombinations(digits[1:]):
                ans.append(s + t)
        return ans


if __name__ == "__main__":
    print(Solution().letterCombinations('234'))
