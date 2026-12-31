from lc_test import *

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:

        occu = {}
        for r, c in reservedSeats:
            if c == 1 or c == 10:
                continue

            if r not in occu:
                occu[r] = {'l', 'c', 'r'}

            if 2 <= c <= 5:
                occu[r].discard('l')
            
            if 4 <= c <= 7:
                occu[r].discard('c')

            if 6 <= c <= 9:
                occu[r].discard('r')

        ans = n * 2

        for s in occu.values():
            ans -= 1 if s else 2            

        return ans


        






if __name__ == "__main__":
    test(Solution(),
        # ('n = 3, reservedSeats = [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]]', 4),
        # ('n = 2, reservedSeats = [[2,1],[1,8],[2,6]]', 2),
        ('n = 4, reservedSeats = [[4,3],[1,4],[4,6],[1,7]]', 4),
    )