class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        maxi = -1

        for l in range(len(s)):
            for r in range(l+1, len(s)):
                if s[l] == s[r]:
                    maxi = max(maxi, r-l-1)

        return maxi
