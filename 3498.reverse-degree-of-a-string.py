#
# @lc app=leetcode id=3498 lang=python3
#
# [3498] Reverse Degree of a String
#

# @lc code=start
class Solution:
    def reverseDegree(self, s: str) -> int:
        ans = 0
        for i, x in enumerate(s):
            ans += (i+1) * (123 - ord(x))

        return ans
        
# @lc code=end



s = "abc"

sol = Solution()
ans = sol.reverseDegree(s)
print(ans)