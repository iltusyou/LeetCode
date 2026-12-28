from lc_test import *

class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        n = len(nums1)
        min_odd = float('inf')
        min_even = float('inf')

        for i in range(n):
            if nums1[i] % 2 == 0:
                min_even = min(min_even, nums1[i])
            else:
                min_odd = min(min_odd, nums1[i])

        if min_odd == float('inf') or min_even == float('inf'):
            return True

        return min_even > min_odd
        

if __name__ == "__main__":
    test(Solution(),
        # ([1,4,7], True),
        ([2,3], False),
    )