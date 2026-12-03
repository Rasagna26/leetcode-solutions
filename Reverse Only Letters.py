class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        x = list(s)
        l = 0
        r = len(x) - 1
        while l < r:
            if not x[l].isalpha():
                l += 1
            elif not x[r].isalpha():
                r -= 1
            else:
                x[l], x[r] = x[r], x[l]
                l += 1
                r -= 1
        return "".join(x)
