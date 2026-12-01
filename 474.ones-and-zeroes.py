#
# @lc app=leetcode id=474 lang=python3
#
# [474] Ones and Zeroes
#

# @lc code=start
class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        dp = [[0] * (n+1) for _ in range(m+1)]        

        def cnt(s: str) -> int:
            i, j = 0, 0
            for c in s:
                if c == '0':
                    i+=1
                else:
                    j+=1

            return (i, j)
        
        for s in strs:
            cnt0, cnt1 = cnt(s)
            for i in range(m, cnt0-1, -1):
                for j in range(n, cnt1-1, -1):
                    dp[i][j] =max(dp[i][j], dp[i-cnt0][j-cnt1]+1)

        return dp[-1][-1]
    
# @lc code=end

# strs = ["10","0001","111001","1","0"]
# m = 5
# n = 3

strs = ["10","0","1"]
m = 1
n = 1

sol = Solution()
ans = sol.findMaxForm(strs, m, n)
print(ans)
