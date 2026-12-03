from lc_test import *

class ATM:

    def __init__(self):
        self.counts = [0, 0, 0, 0, 0] #20, 50, 100, 200, 500
        self.amts = [20, 50, 100, 200, 500]  
       
    def deposit(self, banknotesCount: List[int]) -> None:
        for i, x in enumerate(banknotesCount):
            self.counts[i] += x      

    def withdraw(self, amount: int) -> List[int]:        
        res = [0] * 5

        for i in range(4, -1, -1):
            cnt = min(amount//self.amts[i], self.counts[i])
            res[i] = cnt
            amount -= cnt * self.amts[i]
               
        if amount == 0:
            for i in range(5):
                self.counts[i] -= res[i]
            return res
        else:
            return [-1]


       

null = None
if __name__ == "__main__":
    # run(ATM,
    # ["ATM", "deposit", "withdraw", "deposit", "withdraw", "withdraw"],
    # [[], [[0,0,1,2,1]], [600], [[0,1,0,1,1]], [600], [550]],
    # [None, None, [0,0,1,0,1], None, [-1], [0,1,0,0,1]])

    run(ATM,
        ["ATM","deposit","withdraw"],
        [[],[[0,10,0,3,0]],[500]],
        [null,null,[0,2,0,2,0]])