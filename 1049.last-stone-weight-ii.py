#
# @lc app=leetcode id=1049 lang=python3
#
# [1049] Last Stone Weight II
#

# @lc code=start
class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        s = sum(stones)
        target = s // 2
        dp = [False] * (target+1)

        dp[0] = True

        for stone in stones:
            for i in range(target, stone-1, -1):
                dp[i] = dp[i] or dp[i-stone]

        n = max(i for i, x in enumerate(dp) if x)

        return s - n * 2
    
# @lc code=end

# stones = [2,7,4,1,8,1]
stones = [31,26,33,21,40]

sol = Solution()
ans = sol.lastStoneWeightII(stones)
print(ans)
