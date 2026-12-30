#
# @lc app=leetcode id=3310 lang=python3
#
# [3310] Remove Methods From Project
#
from lc_test import *
# @lc code=start
class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:

        to = defaultdict(list)        

        for a, b in invocations:
            to[a].append(b)            
               
        suspicious = set()        

        def dfs(a):
            suspicious.add(a)            
            
            for b in to[a]:
                if b not in suspicious:
                    dfs(b)                    
                
        dfs(k)

        for a, b in invocations:
            if a not in suspicious and b in suspicious:
                return list(range(n))
                
        return [i for i in range(n) if i not in suspicious]

        



        
# @lc code=end

if __name__ == "__main__":
    test(Solution(),
        ('n = 4, k = 1, invocations = [[1,2],[0,1],[3,2]]', [0,1,2,3]),
        ('n = 5, k = 0, invocations = [[1,2],[0,2],[0,1],[3,4]]', [3,4]),
    )