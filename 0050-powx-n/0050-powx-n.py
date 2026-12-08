class Solution:
    def po(self, x, n):
        if n == 0:
            return 1

        half = self.po(x, n // 2)

        if n % 2 == 0:
            return half * half
        else:
            return x * half * half

    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            return 1/self.po(x,-n)
        return self.po(x,n)
