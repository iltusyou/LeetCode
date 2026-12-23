#
# @lc app=leetcode id=2104 lang=python3
#
# [2104] Sum of Subarray Ranges
#
from lc_test import *
# @lc code=start
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        largest = []
        smallest = []

        s = 0
        ans = 0

        for num in nums:

            cnt = 1
            while largest and largest[-1][0] < num:
                n, c = largest.pop()
                cnt += c
                s -= n * c

            largest.append((num, cnt))
            s += num * cnt

            cnt = 1
            while smallest and smallest[-1][0] > num:
                    n, c = smallest.pop()
                    cnt += c                    
                    s += n * c

            smallest.append((num, cnt))
            s -= num * cnt

            ans += s        
        
        return ans

# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ([1,2,3], 4),
        # ([1,3,3], 4),
        # ([4,-2,-3,4,1], 59),
        ([-72,-68,57,-14,-50,71,-6,-20], 3097)


        # ([5], 0),
        # ([2,2,2],0),
        # ([1,3,2],5),
        # ([2,1,2],3),
        # ([5,1,4,2,3],30),
        # ([3,3,1,1,2,2],20),
        # ([-1000000000,1000000000],2000000000),
        # ([1000000000,-1000000000,1000000000],6000000000)
    )