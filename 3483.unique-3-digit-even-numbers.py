#
# @lc app=leetcode id=3483 lang=python3
#
# [3483] Unique 3-Digit Even Numbers
#
from lc_test import *
# @lc code=start
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:

        h = defaultdict(int)
        for d in digits:
            h[d] += 1  

        ans = 0
        for i in range(1, 10):
            if h[i] == 0:
                continue

            h[i] -= 1

            for j in [2, 4, 6, 8, 0]:
                if h[j] == 0:
                    continue

                h[j] -= 1

                for k in range(10):
                    if h[k] > 0:
                        ans += 1

                h[j] += 1

            h[i] += 1

        return ans

        
        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ([1,2,3,4], 12),
        # ([6,6,6], 1),
        # ([1,3,5], 0),
        # ([0,5,6,6,7], 16),
        ([4,0,0,3,3], 7),
    ) 