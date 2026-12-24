class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        total = sum(arr)
        if total % 3 != 0:
            return False
        target = total // 3
        s = 0
        count = 0
        for i in range(len(arr)):
            s += arr[i]
            if s == target:
                count += 1
                s = 0
        return count >= 3 
