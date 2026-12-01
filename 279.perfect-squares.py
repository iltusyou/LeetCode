#
# @lc app=leetcode id=279 lang=python3
#
# [279] Perfect Squares
#

# @lc code=start
import math


class Solution:
    def numSquares(self, n: int) -> int:
        s = math.floor(math.sqrt(n))+1
        squares = [i**2 for i in range(1, s)]
      
        dp = [float('inf')] * (n+1)
        dp[0] = 0

        for square in squares:
            for j in range(square, n+1):
                dp[j] = min(dp[j], dp[j-square]+1)     
            
        return dp[-1]
        
# @lc code=end

n = 12
n = 1

sol = Solution()
ans = sol.numSquares(n)
print(ans)