from lc_test import *

class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        
        l = max(nums)
        s = min(nums)
        h = set(nums)        

        ans = [i for i in range(s, l+1) if i not in h]
        
        return ans
        






if __name__ == "__main__":
    test(Solution(),
        ([1,4,2,5], [3]),
    )