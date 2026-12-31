from lc_test import *

class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        n = len(nums)
   
        s = nums[0]        
        
        for i in range(1, n):
            if nums[i] == nums[i-1] + 1:
                s += nums[i]
            else:
                break
        
        alt = set(nums)
        
        for i in range(len(alt)+1):
            if s + i not in alt:
                return s + i
        








if __name__ == "__main__":
    test(Solution(),
        # ([1,2,3,2,5], 6),
        # ([3,4,5,1,12,14,13], 15),
        # ([4,5,6,7,8,8,9,4,3,2,7,10,9], 30),
        # ([1,2,3,6,7,9], 8),
        ([1,49,48,47,46,45,44,43,42,41,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2],50)
    )