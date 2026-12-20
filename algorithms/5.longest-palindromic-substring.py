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

            max_span_odd = self.get_max_span_odd(s, i)
            if max_span_odd * 2-1 > length:
                start_index = i - max_span_odd + 1
                length = max_span_odd * 2 - 1

            max_span_even = self.get_max_span_even(s, i)
            if max_span_even * 2 > length:
                start_index = i - max_span_even + 1
                length = max_span_even * 2

        return s[start_index:start_index + length]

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


if __name__ == "__main__":
    s = 'abac'
    print(Solution().longestPalindrome(s))
