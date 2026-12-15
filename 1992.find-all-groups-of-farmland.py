#
# @lc app=leetcode id=1992 lang=python3
#
# [1992] Find All Groups of Farmland
#
from lc_test import *
# @lc code=start
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])

        def expand(r1, c1) -> list[int]:            
            r2, c2 = r1, c1

            while r2 < m - 1 and land[r2+1][c1] == 1:
                r2 += 1

            while c2 < n - 1 and land[r1][c2+1] == 1:                
                c2 += 1

            return [r1, c1, r2, c2]

        ans = []
        for i, row in enumerate(land):
            for j, x in enumerate(row):
                if x == 1 and (i == 0 or land[i-1][j] == 0) and (j == 0 or land[i][j-1] == 0):
                    ans.append(expand(i, j))

        return ans
                    

        
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('land = [[1,0,0],[0,1,1],[0,1,1]]', [[0,0,0,0],[1,1,2,2]]),
    )