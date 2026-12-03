#
# @lc app=leetcode id=264 lang=python3
#
# [264] Ugly Number II
#

# @lc code=start
import heapq
from math import lcm


class Solution:
    def nthUglyNumber(self, n: int) -> int:

        ugly = [1]               
        i2, i3, i5 = 0, 0, 0        
        
        for _ in range(1, n):
            x2 = ugly[i2] * 2
            x3 = ugly[i3] * 3
            x5 = ugly[i5] * 5

            next_num = min(x2, x3, x5)
            ugly.append(next_num)
                        
            if x2 == next_num:
                i2 += 1

            if x3 == next_num:
                i3 += 1

            if x5 == next_num:
                i5 += 1
            
        return ugly[-1]


        

        




            



        

    
# @lc code=end

# n = 10
n = 238
# n = 1
# n = 1352

sol = Solution()
ans = sol.nthUglyNumber(n)
print(ans)