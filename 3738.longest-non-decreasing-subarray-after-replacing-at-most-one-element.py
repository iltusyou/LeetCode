#
# @lc app=leetcode id=3738 lang=python3
#
# [3738] Longest Non-Decreasing Subarray After Replacing at Most One Element
#
from lc_test import *
# @lc code=start
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n < 3:
            return n

        pre = [0] * n
        for i in range(n):
            if i > 0 and nums[i] >= nums[i-1]:
                pre[i] = pre[i-1] + 1
            else:
                pre[i] = 1

        suf = [0] * n
        for i in range(n-1, -1, -1):
            if i < n-1 and nums[i] <= nums[i+1]:
                suf[i] = suf[i+1] + 1
            else:
                suf[i] = 1

        ans = max(max(pre), max(suf))
        for i in range(n):
            if i == 0:
                curr = suf[i+1] + 1
            
            elif i == n - 1:
                curr = pre[i-1] + 1
            
            else:
                if nums[i-1] <= nums[i+1]:
                    curr = pre[i-1] + suf[i+1] + 1
                else:
                    curr = max(pre[i-1], suf[i+1]) + 1

            ans = max(ans, curr)

        return ans
    
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ([1,2,3,1,2], 4),
        # ([2,2,2,2,2], 5),
        # ([4], 1),
        ([3,1,2,5,0,6,7], 6),
    )