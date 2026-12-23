#
# @lc app=leetcode id=907 lang=python3
#
# [907] Sum of Subarray Minimums
#

# @lc code=start
from collections import deque
from lc_test import *

class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        ans = 0
        s = 0
        stack = []

        for x in arr:
            cnt = 1
            while stack and stack[-1][0] > x:
                n, c = stack.pop()                
                cnt += c
                s -= n * c 
                                    
            stack.append((x, cnt))
            s += x * cnt
            ans += s
                        
        ans = ans % (10 ** 9 + 7)
        return ans
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ([3,1,2,4], 17),
    )