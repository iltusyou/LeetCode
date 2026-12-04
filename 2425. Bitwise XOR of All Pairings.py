from lc_test import *

class Solution:
    def xorAllNums(self, nums1: list[int], nums2: list[int]) -> int:
        len1 = len(nums1)
        len2 = len(nums2)        

        ans = 0
        if len2 % 2 == 1:
            for num in nums1:
                ans ^= num

        if len1 % 2 == 1:
            for num in nums2:
                ans  ^= num

        return ans





if __name__ == "__main__":
    test(Solution().xorAllNums,
        (([2,1,3], [10,2,5,0]), 13),
        (([1,2], [3,4]), 0),
    )