#
# @lc app=leetcode id=3732 lang=python3
#
# [3732] Maximum Product of Three Elements After One Replacement
#

# @lc code=start
from lc_test import *

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best1, best2 = 0, 0

        for num in nums:
            n = abs(num)
            if n > best1:
                best2 = best1
                best1 = n
            elif n > best2:
                best2 = n
            
        return best1 * best2 * 100000

        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('nums = [-5,7,0]', 3500000),               
    )