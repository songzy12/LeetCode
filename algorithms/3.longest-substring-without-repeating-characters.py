# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/


class Solution:

    def lengthOfLongestSubstring(self, s):
        max_len = 0
        count = {}

        head = 0
        for tail in range(len(s)):
            if s[tail] in count:
                max_len = max(max_len, tail - head)
                while s[head] != s[tail]:
                    del count[s[head]]
                    head += 1
                # now s[head] == s[tail]
                head += 1
            count[s[tail]] = tail
        return max(max_len, len(s) - head)


if __name__ == "__main__":
    print(Solution().lengthOfLongestSubstring('a'))
    print(Solution().lengthOfLongestSubstring('abba'))
    print(Solution().lengthOfLongestSubstring('abcabc'))
    print(Solution().lengthOfLongestSubstring('edd'))
