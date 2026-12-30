#
# @lc app=leetcode id=486 lang=python3
#
# [486] Predict the Winner
#
from lc_test import *
# @lc code=start
class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        n = len(nums)
        dp = [[0] * n for _ in range(n)]

        for i in range(n):
            dp[i][i] = nums[i]
        
        for l in range(1, n):
            for s in range(n-l):
                left = nums[s] - dp[s+1][s+l]
                right = nums[s+l] - dp[s][s+l-1]                
                dp[s][s+l] = max(left, right)

        return dp[0][n-1] >= 0
                        
        
        
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ([1,5,2], False),
        ([1,5,233,7], True),
    )