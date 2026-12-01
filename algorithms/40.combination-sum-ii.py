# https://leetcode.com/problems/combination-sum-ii/description/


class Solution(object):

    def combinationSum2(self, candidates, target):
        from collections import Counter
        candidatesCounter = [(k, v) for k, v in Counter(candidates).items()]
        return self.combinationSum2WithCounter(candidatesCounter, target)

    def combinationSum2WithCounter(self, candidatesCounter, target):
        if target == 0:
            # valid
            return [[]]

        if not candidatesCounter:
            # invalid
            return []

        result = []
        value, counts = candidatesCounter[0]
        for i in range(counts + 1):
            if target - i * value < 0:
                break

            result_remaining = self.combinationSum2WithCounter(
                candidatesCounter[1:], target - i * value)
            result += [[value] * i + k for k in result_remaining]
        return result


if __name__ == "__main__":
    candidates = [
        23, 29, 8, 24, 5, 7, 25, 29, 18, 18, 32, 29, 30, 5, 9, 23, 27, 15, 28,
        32, 11, 24, 11, 29, 12, 32, 5, 7, 31, 16, 7, 19, 10, 33, 8, 10, 5, 21,
        26, 18, 26, 23, 5, 21, 24, 31, 31, 8, 11, 16, 5, 17, 5, 33, 34, 12, 31,
        26, 7, 27
    ]
    target = 22
    print(Solution().combinationSum2(candidates, target))
