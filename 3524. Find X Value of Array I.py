from lc_test import *

class Solution:
    def resultArray(self, nums: List[int], k: int) -> List[int]:        
        dp = [0] * k
        ans = [0] * k
               
        for num in nums:            
            curr = [0] * k
            for j in range(k):
                next_r = j * num % k
                curr[next_r] += dp[j]
                ans[next_r] += dp[j]

            r = num % k
            curr[r] += 1
            ans[r] += 1
           
            dp = curr

        return ans
        

if __name__ == "__main__":
    test(Solution().resultArray,
        # (([1,2,3,4,5], 3), [9,2,4]),
        (([1,2,4,8,16,32], 4), [18,1,2,0]),
        # (([1,1,2,1,1], 2), [9,6]),
    )