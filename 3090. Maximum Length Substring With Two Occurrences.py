from lc_test import *

class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        left = 0
        l = 0
        ans = 0        
        dic = defaultdict(int)

        for c in s:            
            dic[c] += 1
            l += 1
            
            while dic[c] > 2:
                dic[s[left]] -= 1
                left += 1
                l -= 1

            ans = max(ans, l)

        return ans
        






if __name__ == "__main__":
    test(Solution(),
        ("bcbbbcba", 4),
    )