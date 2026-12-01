# https://leetcode.com/problems/valid-parentheses/description/


class Solution:

    def isValid(self, s):
        stack = []
        for current in s:
            if current in ['(', '[', '{']:
                stack.append(current)
                continue

            if not stack:
                return False

            last = stack[-1]
            if (last, current) in [('(', ')'), ('[', ']'), ('{', '}')]:
                stack.pop()
                continue
            else:
                return False

        return len(stack) == 0


if __name__ == "__main__":
    print(Solution().isValid('{[]}'))
