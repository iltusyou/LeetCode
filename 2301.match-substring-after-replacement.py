#
# @lc app=leetcode id=2301 lang=python3
#
# [2301] Match Substring After Replacement
#

from lc_test import *

# @lc code=start
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        dic = set()
        for old, new in mappings:
            dic.add((old, new))
        
        def same(i: int, sub:str, h: dict):
            for j in range(len(sub)):
                if s[i+j] != sub[j] and (sub[j], s[i+j]) not in h:                    
                    return False

            return True

        for i in range(len(s)-len(sub)+1):            
            if same(i, sub, dic):
                return True

        return False

        

        

# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        # ('s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]', True),
        # ('s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]', False),
        ('s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]', True),
    )