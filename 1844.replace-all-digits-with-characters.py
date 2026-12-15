#
# @lc app=leetcode id=1844 lang=python3
#
# [1844] Replace All Digits with Characters
#

# @lc code=start
from lc_test import *

class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []
        for i, c in enumerate(s):
            if i % 2 == 0:
                ans.append(c)
            else:
                new_o = ord(s[i-1]) + int(s[i])
                ans.append(chr(new_o))

        return ''.join(ans)

# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('s = "a1c1e1"', "abcdef"),        
        ('s = "z1"', "za"),    
    )

