#
# @lc app=leetcode id=2571 lang=python3
#
# [2571] Minimum Operations to Reduce an Integer to 0
#

# @lc code=start
class Solution:
    def minOperations(self, n: int) -> int:        
        def countLast1(b):
            cnt = 0
            while int(b) & 1:
                cnt += 1
                b >>= 1

            return cnt

        ans = 0

        while n != 0:            
            if n % 2 == 0:
                n >>= 1

            else:
                cnt = countLast1(n)
                if cnt == 1:
                    n -= 1
                else:
                    n += 1

                ans += 1

        return ans
            
# @lc code=end

n = 39

sol = Solution()
ans = sol.minOperations(n)
print(ans)