# https://leetcode.com/problems/longest-palindromic-subsequence/description/

class Solution(object):
    def longestPalindromeSubseq(self, s):
        self.s = s
        self.dp = {}
        return self.compute_dp(0, len(s)-1)

    def compute_dp(self, i, j):
        """Here we define dp[i, j] as the length of the longest palindromic subsequence in s[i:j+1].
        """
        if i > j:
            return 0
        if i == j:
            return 1
        if (i, j) in self.dp:
            return self.dp[(i, j)]

        if self.s[i] == self.s[j]:
            self.dp[(i, j)] = 2 + self.compute_dp(i + 1, j-1)
            return self.dp[(i, j)]

        self.dp[(i, j)] = max(self.compute_dp(i+1, j), self.compute_dp(i, j-1))
        return self.dp[(i, j)]


if __name__ == "__main__":
    s = "bbbab"
    print(Solution().longestPalindromeSubseq(s))
