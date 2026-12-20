# https://leetcode.com/problems/reverse-integer/description/
#
# If reversing x causes the value to go outside the signed 32-bit integer range
# [-2^31, 2^31 - 1], then return 0.

class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1

        lx = 0
        x = abs(x)
        while x:
            if self.toBeOutside(lx, sign):
                return 0
            lx = 10 * lx + x % 10
            x //= 10

        lx = sign * lx
        return lx

    def toBeOutside(self, lx, sign):
        if sign == 1 and lx > (2**31 - 1) // 10:
            return True
        if sign == -1 and lx > 2**31 // 10:
            return True
        return False


if __name__ == "__main__":
    x = -123
    print(Solution().reverse(x))

    x = 1534236469
    print(Solution().reverse(x))
