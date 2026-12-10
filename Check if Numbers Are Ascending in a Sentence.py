class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        x = 0
        for i in s.split():
            if i.isdigit():
                num = int(i)
                if num > x:
                    x = num
                else:
                    return False
        return True
