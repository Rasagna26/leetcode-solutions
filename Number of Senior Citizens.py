class Solution:
    def countSeniors(self, details: List[str]) -> int:
        c = 0
        for i in range(len(details)):
            s = details[i][11] + details[i][12]
            if int(s) > 60:
                c += 1
        return c
