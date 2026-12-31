#
# @lc app=leetcode id=3345 lang=python3
#
# [3345] Smallest Divisible Digit Product I
#
from lc_test import *
# @lc code=start
class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        for i in range(11):
            curr = n + i
            
            tens = curr // 10
            if tens == 0:
                tens = 1
            ones = curr % 10

            if (tens * ones) % t == 0:
                return curr

        
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('n = 15, t = 3', 16),
        ('n = 1, t = 2', 2),
    )