from lc_test import *

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = set()

        for b in bulbs:
            if b not in s:
                s.add(b)
            else:
                s.remove(b)

        ans = sorted(s)

        return ans
        






if __name__ == "__main__":
    test(Solution(),
        ([10,30,20,10], [20,30]),
    )