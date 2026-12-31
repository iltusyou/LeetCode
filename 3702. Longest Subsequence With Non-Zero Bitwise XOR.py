from lc_test import *

class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        n = len(nums)

        x = 0
        has_non_zero = False

        for i in range(n):
            x = x ^ nums[i]
            if nums[i] != 0:
                has_non_zero = True

        if x != 0:
            return n
        elif has_non_zero:
            return n-1
        return 0


        






if __name__ == "__main__":
    test(Solution(),
        # ([1,2,3], 2),
        ([2,3,4], 3),
    )