#
# @lc app=leetcode id=835 lang=python3
#
# [835] Image Overlap
#
from lc_test import *
# @lc code=start
class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        n = len(img1)
        dic = defaultdict(int)        
                    
        img1_1s = []
        for i, row in enumerate(img1):
            for j, x in enumerate(row):
                if x == 1:
                    img1_1s.append((i,j))
        
        if not img1_1s:
            return 0

        for i2, row in enumerate(img2):
            for j2, x in enumerate(row):
                if x == 1:
                    for i1, j1 in img1_1s:
                        dic[(i2-i1, j2-j1)] += 1
        
        if not dic.values():
            return 0
        
        ans = max(dic.values())
        return ans
                    

        


        
                

        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('img1 = [[1,1,0],[0,1,0],[0,1,0]], img2 = [[0,0,0],[0,1,1],[0,0,1]]', 3),
        (([[1]], [[0]]), 0),
    )