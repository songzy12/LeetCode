# https://leetcode.com/problems/zigzag-conversion/description/

class Solution:
    # @return a string
    def convert(self, s, nRows):
        table = ['' for i in range(nRows)]

        length = len(s)
        index = 0
        while index < length:
            # down direction
            for i in range(nRows):
                if index == length:
                    break
                table[i] = table[i]+s[index]
                index = index+1
            # up direction
            for i in range(nRows-2, 0, -1):
                if index == length:
                    break
                table[i] = table[i]+s[index]
                index = index+1
        return ''.join(table)


if __name__ == "__main__":
    s = 'ABCD'
    nRows = 2
    print(Solution().convert(s, nRows))

    s = 'A'
    nRows = 3
    print(Solution().convert(s, nRows))

    s = "PAYPALISHIRING"
    nRows = 3
    print(Solution().convert(s, nRows))
