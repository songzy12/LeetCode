# https://leetcode.com/problems/longest-palindromic-substring/description/

class Solution:

    def longestPalindrome(self, s):
        start_index = 0
        length = 0
        for i in range(len(s)):
            # Check whether we can increase length by 1 or 2.
            # Note: it is impossible to increase the length by 3, since if that
            # that were possible, we would have already increased the length by
            # 1 in previous iterations (removing the head and tail).
            if self.isPalindrome(s[i - length:i + 1]):
                start_index = i - length
                length = length + 1
            elif i - length - 1 >= 0 and self.isPalindrome(
                    s[i - length - 1:i + 1]):
                start_index = i - length - 1
                length = length + 2
        return s[start_index:start_index + length]

    def isPalindrome(self, s):
        return s == s[::-1]


if __name__ == "__main__":
    s = 'abac'
    print(Solution().longestPalindrome(s))
