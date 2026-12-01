# https://leetcode.com/problems/combination-sum-iv/description/
#
# let dp[i] be the number of combinations that add up to i
# then, consider each valid combination, we can classify them by the last num
# so, dp[i] = sum(dp[i - x] for x in nums if i >= x)


class Solution(object):

    def combinationSum4(self, nums, target):
        dp = [0] * (target + 1)
        dp[0] = 1
        for cur_target in range(1, target + 1):
            for x in nums:
                if cur_target >= x:
                    dp[cur_target] += dp[cur_target - x]
        return dp[target]


if __name__ == "__main__":
    print(Solution().combinationSum4([1, 2, 3], 4))
