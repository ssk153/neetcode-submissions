class Solution:
    def mySqrt(self, x: int) -> int:
        if x <= 1:
            return x
        if x <= 3:
            return 1
        for i in range(x+1//2):
            if i*i > x:
                return i - 1
            elif i*i < x:
                continue
            else:
                return i
            