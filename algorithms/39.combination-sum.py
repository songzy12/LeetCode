# https://leetcode.com/problems/combination-sum/description/

class Solution:

    def combinationSum(self, candidates, target):
        if target == 0:
            # valid
            return [[]]

        if len(candidates) == 0:
            # invalid
            return []

        result = []
        for i in range(target // candidates[0] + 1):
            result_remaining = self.combinationSum(candidates[1:],
                                                   target - i * candidates[0])

            result += [[candidates[0]] * i + k for k in result_remaining]
        return result


if __name__ == "__main__":
    print(Solution().combinationSum([8, 7, 4, 3], 11))
