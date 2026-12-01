#
# @lc app=leetcode id=1357 lang=python3
#
# [1357] Apply Discount Every n Orders
#

# @lc code=start
from collections import defaultdict


class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer = 1

        self.priceDic = {}
        for i, p in list(zip(products, prices)):
            self.priceDic[i] = p              

    def getBill(self, product: list[int], amount: list[int]) -> float:

        bill = sum(self.priceDic[p] * a for p, a in zip(product, amount))        
        
        if self.customer % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)

        self.customer += 1 

        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
# @lc code=end

ops = ["Cashier","getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
parms = [
    [3, 50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],
    [[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]
    ]

n = parms[0][0]
discount = parms[0][1]
products = parms[0][2]
prices = parms[0][3]

obj = Cashier(n, discount, products, prices)

ans = [None]
for i in range(1, len(parms)):
    a = obj.getBill(parms[i][0], parms[i][1])
    ans.append(a)

print(ans)