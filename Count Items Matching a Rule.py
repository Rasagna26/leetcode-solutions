class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        c = 0
        for item in items:
            if ruleKey == "type":
                if item[0] == ruleValue:
                    c += 1
            elif ruleKey == "color":
                if item[1] == ruleValue:
                    c += 1
            elif ruleKey == "name":
                if item[2] == ruleValue:
                    c += 1
        return c
