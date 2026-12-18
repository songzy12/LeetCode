# https://leetcode.com/problems/profitable-schemes/description/

class Solution:

    def profitableSchemes(self, G, P, group, profit):
        """
        :type G: int
        :type P: int
        :type group: List[int]
        :type profit: List[int]
        :rtype: int
        """

        dp = [[0] * (G + 1) for i in range(P + 1)]
        dp[0][0] = 1
        for p, g in zip(profit, group):
            for i in range(P, -1, -1):
                for j in range(G - g, -1, -1):
                    dp[min(i + p, P)][j + g] += dp[i][j]
        return sum(dp[P]) % (10**9 + 7)

G = 10
P = 5
group = [2, 3, 5]
profit = [6, 7, 8]
print(Solution().profitableSchemes(G, P, group, profit))

# dp[i][j] means the count of schemes with i profit and j members.
