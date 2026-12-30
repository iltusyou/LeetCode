#
# @lc app=leetcode id=672 lang=python3
#
# [672] Bulb Switcher II
#
from lc_test import *
# @lc code=start
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        
        n = min(n, 6)
        if presses % 2 == 1:
            presses = min(presses, 3)
        else:
            presses = min(presses, 4)

        init = (1 << n) - 1 

        b1, b2, b3, b4 = init, 0, 0, 0

        for i in range(n):           
            if i % 2 == 1:
                b2 = b2 ^ (1 << i)
            if i % 2 == 0:
                b3 = b3 ^ (1 << i)
            if i % 3 == 0:
                b4 = b4 ^ (1 << i)

        print(bin(b1), bin(b2), bin(b3), bin(b4))

        s = { init } 
        marks = [b1, b2, b3, b4]

        for _ in range(presses):
            new_s = set()

            for x in s:
                for mark in marks:
                    new_s.add(x^mark)                
            s = new_s              

        return len(s)

        





        
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('n = 3, presses = 1', 4),
        # ('n = 3, presses = 2', 7),
        # ('n = 3, presses = 4', 8),
        ('n = 6, presses = 1', 4),
    )