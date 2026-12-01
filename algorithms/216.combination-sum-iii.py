# https://leetcode.com/problems/combination-sum-iii/description/


class Solution(object):

    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        return self.combinationSum3Helper(k, n, 1)

    def combinationSum3Helper(self, k, n, cur_num):
        if n == 0:
            if k == 0:
                # valid
                return [[]]
            # invalid
            return []

        if cur_num == 10:
            # invalid
            return []
        if n < cur_num:
            # invalid
            return []

        res1 = self.combinationSum3Helper(k - 1, n - cur_num, cur_num + 1)
        res2 = self.combinationSum3Helper(k, n, cur_num + 1)
        return res2 + [[cur_num] + r for r in res1]


if __name__ == "__main__":
    k, n = 3, 9
    print(Solution().combinationSum3(k, n))
