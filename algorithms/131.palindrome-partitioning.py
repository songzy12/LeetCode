# https://leetcode.com/problems/palindrome-partitioning/description/

class Solution:
    def partition(self, s):
        self.s = s
        self.cache = {}

        return self.getPartitions(s, 0)

    def getPartitions(self, s, i):
        if i == len(s):
            return [[]]
        ans = []
        for j in range(i, len(s)):
            if self.isPalindrome(i, j):
                for rest in self.getPartitions(s, j+1):
                    ans.append([s[i:j+1]] + rest)
        return ans

    def isPalindrome(self, i, j):
        if (i, j) in self.cache:
            return self.cache[(i, j)]

        if i >= j:
            return True

        if self.s[i] == self.s[j] and self.isPalindrome(i+1, j-1):
            self.cache[(i, j)] = True
        else:
            self.cache[(i, j)] = False
        return self.cache[(i, j)]


if __name__ == "__main__":
    s = 'abbab'
    print(Solution().partition(s))
