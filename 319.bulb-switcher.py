#
# @lc app=leetcode id=319 lang=python3
#
# [319] Bulb Switcher
#
from lc_test import *
# @lc code=start
class Solution:
    def bulbSwitch(self, n: int) -> int:        
        i = 1
        while i**2 <= n:            
            i += 1 

        return i-1
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        (3, 1),
        (1, 1),
        (0, 0),
        (20, 4),
    ) 