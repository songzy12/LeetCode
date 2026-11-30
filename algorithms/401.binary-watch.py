# https://leetcode.com/problems/binary-watch/description/


class Solution:

    def __init__(self):
        self.memo = {}

        for hour in range(0, 12):
            for minute in range(0, 60):
                turnedOn = self.getTurnedOn(hour, minute)
                timeRead = self.getRead(hour, minute)
                if turnedOn not in self.memo:
                    self.memo[turnedOn] = []
                self.memo[turnedOn].append(timeRead)

    def getTurnedOn(self, hour, minute):
        return bin(hour).count('1') + bin(minute).count('1')

    def getRead(self, hour, minute):
        return f"{hour}:{minute:02d}"

    def readBinaryWatch(self, turnedOn: int) -> list[str]:
        return self.memo.get(turnedOn, [])


if __name__ == "__main__":
    num = 1
    print(Solution().readBinaryWatch(num))
