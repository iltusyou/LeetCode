from lc_test import *

class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        n = len(nums)
        stack = []

        for i, num in enumerate(nums):
            if not stack or num < nums[stack[-1]]:                
                stack.append(i)

        ans = 0

        for j in range(n-1, -1, -1):
            while stack and nums[j] >= nums[stack[-1]]:
                ans = max(ans, j - stack[-1])
                stack.pop()
                              
        return ans
      

if __name__ == "__main__":
    test(Solution().maxWidthRamp,
        ([6,0,8,2,1,5], 4),
        ([9,8,1,0,1,9,4,0,4,1], 7),
        ([3,4,0], 1),
    )