# https://leetcode.com/problems/valid-palindrome/description/

class Solution:
    def isPalindrome(self, s):
        s = list(filter(lambda x: x.isalnum(), s.lower()))
        return s == s[::-1]


if __name__ == "__main__":
    for s in ('1a2', ''):
        print(Solution().isPalindrome(s))
