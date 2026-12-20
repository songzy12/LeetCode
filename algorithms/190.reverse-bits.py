# https://leetcode.com/problems/reverse-bits/description/

class Solution:
    def reverseBits(self, n):
        r = 0
        for i in range(32):
            r = 2*r + ((n >> i) & 1)
        return r


if __name__ == "__main__":
    n = 43261596
    print(Solution().reverseBits(n))
