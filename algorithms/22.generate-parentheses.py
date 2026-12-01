# https://leetcode.com/problems/generate-parentheses/description/


class Solution:
    def generateParenthesis(self, n):
        ans = []
        nleft = 0
        nright = 0
        cur_s = ''
        self.dfs(nleft, nright, cur_s, n, ans)
        return ans

    def dfs(self, nleft, nright, cur_s, n, ans):
        if nleft == n:
            while nright < n:
                cur_s += ')'
                nright += 1
            ans.append(cur_s)
            return

        # nleft < n and nleft == nright:
        if nleft == nright:
            self.dfs(nleft + 1, nright, cur_s + '(', n, ans)
            return

        # nleft < n and nleft > nright:
        self.dfs(nleft + 1, nright, cur_s + '(', n, ans)
        self.dfs(nleft, nright + 1, cur_s + ')', n, ans)


if __name__ == "__main__":
    print(Solution().generateParenthesis(3))
