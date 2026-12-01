#
# @lc app=leetcode id=322 lang=python3
#
# [322] Coin Change
#

# @lc code=start
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        

        for coin in coins:
            for j in range(coin, amount+1):
                if j - coin >= 0:
                    dp[j] = min(dp[j], dp[j - coin]+1)



        return dp[-1] if dp[-1] != float('inf') else -1
# @lc code=end

# coins = [1,2,5]
# amount = 11

# coins = [2]
# amount = 3

# coins = [2147483647]
# amount = 2 

coins = [1,2147483647]
amount = 2

sol = Solution()
ans = sol.coinChange(coins, amount)
print(ans)