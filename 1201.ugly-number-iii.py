#
# @lc app=leetcode id=1201 lang=python3
#
# [1201] Ugly Number III
#

# @lc code=start
from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def count(x):
            return x//a + x//b + x//c - x//lcm(a,b) - x//lcm(b,c) - x//lcm(a,c) + x//lcm(a,b,c)

        left = min(a, b, c)
        right = left * n

        while left <= right:
            mid = (left + right) // 2
            midCount = count(mid)
            
            if midCount < n:
                left = mid+1
            
            else:
                right = mid - 1
                        
        return left

        
# @lc code=end

n = 4
a = 2
b = 3
c = 4

sol = Solution()
ans = sol.nthUglyNumber(n, a, b, c)
print(ans)