from collections import defaultdict
import heapq
from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        
        n = len(items)
        items = sorted(items)

        free = defaultdict(int)

        for i in range(n):
            factor, _ = items[i]
          
            if i > 0 and factor == items[i-1][0]:
                continue

            for j in range(i+1, n):
                if items[j][0] % factor == 0:
                    free[factor] += 1        

        dp = [0] * (budget+1)

        for factor, price in items:            
            for j in range(budget, price-1, -1):
                dp[j] = max(dp[j], dp[j-price] + free[factor] + 1)
            
        for _, price in items:
            for j in range(price, budget+1):
                dp[j] = max(dp[j], dp[j-price]+1)            

        return dp[-1]


# items = [[6,2],[2,6],[3,4]]
# budget = 9

items = [[2,4],[3,2],[4,1],[6,4],[12,4]]
budget = 8

items = [[50,1],[25,1]]
budget = 2

sol = Solution()
ans = sol.maximumSaleItems(items, budget)
print(ans)