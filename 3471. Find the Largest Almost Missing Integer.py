from lc_test import *

class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        cnts = Counter(nums)

        if n == k:
            return max(nums)

        if k > 1:
            alts = [i for i in (nums[0], nums[-1]) if cnts[i] == 1]            
        else:
            alts = [i for i in cnts if cnts[i] == 1]

        return max(alts, default= -1)
            
        






if __name__ == "__main__":
    test(Solution(),
        # ('nums = [3,9,2,1,7], k = 3', 7),
        # ('nums = [3,9,7,2,1,7], k = 4', 3),
        # ('nums = [0,0], k = 1', -1),
        ('nums = [0,0], k = 2', 0),
    )