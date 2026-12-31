from lc_test import *

class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:

        s = set(nums)

        for i in range(1, len(nums)+2):
            p = k * i
            if p not in s:
                return p

        





if __name__ == "__main__":
    test(Solution(),
        ('nums = [8,2,3,4,6], k = 2', 10),
    )