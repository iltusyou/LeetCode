#
# @lc app=leetcode id=494 lang=python3
#
# [494] Target Sum
#

# @lc code=start
from collections import defaultdict, deque


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        target = abs(target)
        s = sum(nums)
        if s < target:
            return 0

        if (s + target) % 2 == 1:
            return 0        

        t = (s + target) // 2
     
        dp = [0] * (s+1)
        dp[0] = 1

        for num in nums:
            for i in range(t, -1, -1):
                dp[i] = dp[i] + dp[i-num]

        return dp[t]

   
            

        
        
# @lc code=end


# nums = [1,1,1,1,1]
# target = 3

# nums = [1]
# target = 2

# nums = [1000]
# target = -1000

nums = [1,1,1,1]
target = -1000

sol = Solution()
ans = sol.findTargetSumWays(nums, target)
print(ans)