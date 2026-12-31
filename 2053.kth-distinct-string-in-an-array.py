#
# @lc app=leetcode id=2053 lang=python3
#
# [2053] Kth Distinct String in an Array
#
from lc_test import *
# @lc code=start
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = Counter(arr)        
        cnts = [key for key, v in h.items() if v == 1]

        if len(cnts) < k:
            return ""
        else:
            return cnts[k-1]
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('arr = ["d","b","c","b","c","a"], k = 2', 'a'),
    )