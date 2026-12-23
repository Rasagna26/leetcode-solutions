class Solution:
    def countAsterisks(self, s: str) -> int:
        count = 0
        flag = True

        for ch in s:
            if ch == '|':
                flag = not flag
            elif ch == '*' and flag:
                count += 1

        return count
