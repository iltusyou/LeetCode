#
# @lc app=leetcode id=2958 lang=python3
#
# [2958] Length of Longest Subarray With at Most K Frequency
#
from lc_test import *
# @lc code=start
class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        left = 0
        l = 0
        ans = 0        
        dic = defaultdict(int)

        for num in nums:            
            dic[num] += 1
            l += 1
            
            while dic[num] > k:
                dic[nums[left]] -= 1
                left += 1
                l -= 1

            ans = max(ans, l)

        return ans



        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('nums = [1,2,3,1,2,3,1,2], k = 2', 6),
        ('nums = [1,2,1,2,1,2,1,2], k = 1', 2),
        # ('nums = [1], k = 1', 1),
    )