# https://leetcode.com/problems/combinations/description/


class Solution(object):

    def combine(self, n, k):
        if k == 0:
            return [[]]

        if n == k:
            return [[i for i in range(1, n + 1)]]

        with_n = [comb + [n] for comb in self.combine(n - 1, k - 1)]
        without_n = self.combine(n - 1, k)
        return with_n + without_n


if __name__ == "__main__":
    print(Solution().combine(4, 2))
