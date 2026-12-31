from lc_test import *

class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s, p = 0, 1
        t = n

        while t > 0:
            d = t % 10
            s += d
            p *= d
            t //= 10

        return n % (s+p) == 0    
            
        






if __name__ == "__main__":
    test(Solution(),
        (99, True),
    )