# https://leetcode.com/problems/palindromic-substrings/description/

class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        ans = 0
        for i in range(len(s)):
            # a[i]
            ans += self.get_max_span_odd(s, i)
            # a[i], a[i+1]
            ans += self.get_max_span_even(s, i)
        return ans

    def get_max_span_odd(self, s, i):
        """Centering at index i, the max span of odd-length palindrome.
        Then, the number of palindromic substrings with this center is equal to c.
        """
        c = 0
        while i + c < len(s) and i - c >= 0 and s[i+c] == s[i-c]:
            c += 1
        return c

    def get_max_span_even(self, s, i):
        """Centering between index i and i+1, the max span of even-length palindrome.
        Then, the number of palindromic substrings with this center is equal to c.
        """
        c = 0
        while i+1+c < len(s) and i-c >= 0 and s[i+1+c] == s[i-c]:
            c += 1
        return c
