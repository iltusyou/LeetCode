from lc_test import *

class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        
        stack = []
        
        for i, price in enumerate(prices):    
            while stack and price <= prices[stack[-1]]:
                idx = stack.pop()
                prices[idx] -= price

            stack.append(i)
    
        return prices





if __name__ == "__main__":
    test(Solution().finalPrices,
        # ([8,4,6,2,3], [4,2,4,2,3]),
        # ([1,2,3,4,5], [1,2,3,4,5]),
        ([8,7,4,2,8,1,7,7,10,1], [1,3,2,1,7,0,0,6,9,1]),
    )