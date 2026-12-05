class Solution:
    def generateTheString(self, n: int) -> str:
        res=""
        if n%2!=0:
            res+=n*'a'
        else:
            res+=(n-1)*'a'+'b'
        return res
