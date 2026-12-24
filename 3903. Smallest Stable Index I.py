from lc_test import *

class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)

        smallest = [0] * n
        smallest[n-1] = nums[n-1]

        for i in range(n-2, -1, -1):
            smallest[i] = min(nums[i], smallest[i+1])

        largest = 0
        for i in range(n):
            largest = max(largest, nums[i])
            if largest - smallest[i] <= k:
                return i

        return -1
        






if __name__ == "__main__":
    test(Solution(),
        ('nums = [5,0,1,4], k = 3', 3),
    ) 