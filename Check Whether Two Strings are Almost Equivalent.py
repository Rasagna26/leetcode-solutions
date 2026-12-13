class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        dict1 = {}
        dict2 = {}
        for i in word1:
            if i not in dict1:
                dict1[i] = 1
            else:
                dict1[i] += 1
        for i in word2:
            if i not in dict2:
                dict2[i] = 1
            else:
                dict2[i] += 1
        for ch in "abcdefghijklmnopqrstuvwxyz":
            if abs(dict1.get(ch, 0) - dict2.get(ch, 0)) > 3:
                return False
        return True
