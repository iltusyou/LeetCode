from lc_test import *

class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        def digitSum(i, num):
            res = 0
            while num > 0:
                res += num % 10
                if res > i:
                    return False
                num //= 10

            return res == i

        for i, num in enumerate(nums):
            if digitSum(i, num):
                return i
        
        return -1






if __name__ == "__main__":
    test(Solution().smallestIndex,
        ([1,3,2], 2),
        ([1,10,11], 1),
        ([1,2,3], -1),
    )