from lc_test import *

class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr1 = [nums[0]]
        arr2 = [nums[1]]

        for i in range(2, n):
            if arr1[-1] > arr2[-1]:
                arr1.append(nums[i])
            else:
                arr2.append(nums[i])

        arr1.extend(arr2)

        return arr1
        

if __name__ == "__main__":
    test(Solution(),
        ([5,4,3,8], [5,3,4,8]),
    )