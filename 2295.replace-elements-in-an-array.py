#
# @lc app=leetcode id=2295 lang=python3
#
# [2295] Replace Elements in an Array
#

from lc_test import *
# @lc code=start
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        h = {}
        for i, num in enumerate(nums):
            h[num] = i

        for old, new_ in operations:
            h[new_]=h[old]
            h.pop(old)

        ans = [0] * len(nums)

        for v, i in h.items():            
            ans[i] = v

        return ans


        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]', [3,2,7,1]),
        # ('nums = [1,2], operations = [[1,3],[2,1],[3,2]]', [2,1]),
        ('nums = [1,2], operations = [[1,5],[2,1],[1,4]]', [5,4]),
        
    )
