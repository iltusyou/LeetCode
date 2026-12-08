

from lc_test import *

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        s = sum(nums)

        prefix_sum = 0
        minDiff = float('inf')
        ans = 0

        for i in range(n):
            prefix_sum += nums[i]
            suffix_sum = s - prefix_sum
            prefix_average_difference = prefix_sum//(i+1)
            suffix_average_difference = suffix_sum//(n-i-1) if (n-i-1) > 0 else 0
            average_difference = abs(prefix_average_difference - suffix_average_difference)

            if average_difference < minDiff:
                minDiff = average_difference
                ans = i

        return ans
        




if __name__ == "__main__":
    test(Solution().minimumAverageDifference,
        ([2,5,3,9,5,3], 3),
        ([0], 0),
    )