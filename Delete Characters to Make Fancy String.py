class Solution:
    def makeFancyString(self, s: str) -> str:
        x = ""
        for i in range(len(s)):
            if len(x) < 2 or x[-1] != s[i] or x[-2] != s[i]:
                x += s[i]
        return x
