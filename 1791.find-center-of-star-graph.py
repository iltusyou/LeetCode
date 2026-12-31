#
# @lc app=leetcode id=1791 lang=python3
#
# [1791] Find Center of Star Graph
#
from lc_test import *
# @lc code=start
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s = set(edges[0])
        u, v = edges[1]
        if u in s:
            return u
        else:
            return v


# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ([[1,2],[5,1],[1,3],[1,4]], 1),
    )