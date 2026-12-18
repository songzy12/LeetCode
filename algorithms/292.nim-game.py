# https://leetcode.com/problems/nim-game/description/

class Solution(object):
    def canWinNim(self, n):
        """
        :type n: int
        :rtype: bool
        """
        return True if n % 4 else False

