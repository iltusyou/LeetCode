from lc_test import *

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        diff = [0] * n
        for i in range(1, n):
            diff[i] = nums[i] - nums[i-1]
            
   
        pre = [2] * n
        suf = [2] * n

        pre[0] = 1
        suf[n-1] = 1

        for i in range(2, n):
            if diff[i] == diff[i-1]:
                pre[i] = pre[i-1] + 1
            
        for i in range(n-3, -1, -1):
            if diff[i+1] == diff[i+2]:
                suf[i] = suf[i+1] + 1            
   
        ans = max(suf[1], pre[n-2]) + 1

        for i in range(1, n-1):
         
            left_allow = i > 1 and nums[i-1] + diff[i-1] * 2 == nums[i+1]
            right_allow = i < n-2 and nums[i+1] - diff[i+2] * 2 == nums[i-1]
            
            if left_allow and right_allow:
                curr = pre[i-1] + suf[i+1] + 1
            else:
                left = pre[i-1] + 1
                if left_allow:
                    left += 1
                    
                right = suf[i+1] + 1
                if right_allow:
                    right += 1
                curr = max(left, right)
                                                  
            ans = max(ans, curr)           

        return ans
       







if __name__ == "__main__":
    test(Solution(),
        # ([9,7,5,10,1], 5),
        # ([1,2,6,7], 3),
        # ([1,1,3,4], 4),
        # ([19334,19334,24488,58213,19334,19334,19334,19334,19334,19334],7),
        # ([45165,45154,42337,45132,45121,45110], 6),
        # ([1,2,9,4,5], 5),
        # ([1,2,9,4,7], 4),
        # ([1,2,3,4,100,10,13], 5),
        ([1,1,1,1], 4),

    )

    # [1,2,3,2,2]
    # [3,2,2,2,1]