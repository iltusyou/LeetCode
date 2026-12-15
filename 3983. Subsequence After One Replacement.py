from lc_test import *

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        nt, ns = len(t), len(s)
        
        pre = [nt] * (ns + 1)
        pre[0] = -1

        i, j = 0 , 0

        while i < ns and j < nt:
            if(s[i] == t[j]):                
                i += 1
                pre[i] = j
            j += 1        
                    
        suf = [-1] * (ns + 1)
        suf[-1] = nt

        i, j = ns - 1, nt - 1

        while i > -1 and j > -1:
            if s[i] == t[j]:                
                suf[i] = j
                i -= 1
            j -= 1        

        for i in range(ns):
            if suf[i+1] - pre[i] > 1:
                return True

        return False


if __name__ == "__main__":
    test(Solution(),
        # ('s = "cat", t = "chat"', True),               
        # ('s = "plane", t = "apple"', False),  
        ('s = "axc", t = "abc"', True),  
        # ('s = "ab", t = "b"', False)
    )