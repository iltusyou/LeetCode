#
# @lc app=leetcode id=1621 lang=python3
#
# [1621] Number of Sets of K Non-Overlapping Line Segments
#

from lc_test import *
# @lc code=start
class Solution:
    def numberOfSets(self, n: int, k: int) -> int:

        # 組合數學的解法
        # return comb(n+k-1, 2*k) %  (10**9 + 7 ) 
        
        dp = [[0] * (k+1) for _ in range(n+1)]                
        

        for i in range(n+1):
            for j in range(k+1):
                if j > i-1:
                    dp[i][j] = 0
                elif j == 0:
                    dp[i][j] = 1                
                else:
                    dp[i][j] = (dp[i-1][j] - dp[i-2][j]) + dp[i-1][j-1] + dp[i-1][j]

            
        ans = dp[-1][-1] % (10**9 + 7 )
        return ans            
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('n = 4, k = 2', 5),
        # ('n = 3, k = 1', 3),
    )