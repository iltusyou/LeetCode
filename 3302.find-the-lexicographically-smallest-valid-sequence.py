#
# @lc app=leetcode id=3302 lang=python3
#
# [3302] Find the Lexicographically Smallest Valid Sequence
#
from lc_test import *
# @lc code=start
class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        if len(word2) == 1:
            return [0]
        
        n1, n2 = len(word1), len(word2)

        suf = [-1] * n2
        i2 = n2 - 1
        
        for i1 in range(n1-1, -1, -1):
            if word1[i1] == word2[i2]:                
                suf[i2] = i1
                i2 -= 1

                if i2 == -1:
                    break        

        suf.append(n1)

        ans = []
        j = 0
        change = False

        for i in range(n1):
            if word1[i] == word2[j]:
                ans.append(i)
                j += 1

            elif not change and i < suf[j+1]:
                change = True
                ans.append(i)
                j += 1
        
            if j == n2:
                return ans

        return []



            


# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('word1 = "vbcca", word2 = "abc"', [0,1,2]),
        # ('word1 = "bacdc", word2 = "abc"', [1,2,4]),
        # ('word1 = "ccbccccbcc", word2 = "b"', [0]),
        # ('word1 = "ghhgghhhhhh", word2 = "gg"', [0,1]),
        ('word1 = "bdedecdaabcbcabacbdb", word2 = "bbce"', [0,9,10,11]),
    )