# https://leetcode.com/problems/valid-palindrome-ii/description/

class Solution(object):
    def validPalindrome(self, s):
        check, i, j = self.isPalindrome(s, 0, len(s) - 1)
        if check:
            return True
        return self.isPalindrome(s, i, j-1)[0] or self.isPalindrome(s, i+1, j)[0]

    def isPalindrome(self, s, i, j):
        """Returns whether the substring s[i:j+1] is a palindrome."""
        while i < j:
            if s[i] != s[j]:
                return False, i, j
            i += 1
            j -= 1
        return True, i, j
