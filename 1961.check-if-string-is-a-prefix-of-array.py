#
# @lc app=leetcode id=1961 lang=python3
#
# [1961] Check If String Is a Prefix of Array
#
from lc_test import *
# @lc code=start
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0
        for word in words:

            if len(word) > n - i:
                return False
            
            for w in word:
                if s[i] != w:
                    return False
                i += 1
                if i == n:
                    return True

        return False


            


        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('s = "iloveleetcode", words = ["i","love","leetcode","apples"]', True),
        ('s = "a", words = ["aa","aaaa","banana"]', False),
    )