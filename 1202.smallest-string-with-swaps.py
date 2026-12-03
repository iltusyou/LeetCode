#
# @lc app=leetcode id=1202 lang=python3
#
# [1202] Smallest String With Swaps
#

# @lc code=start
from collections import defaultdict


class UnionFind:
    def __init__(self, n: int):
        self._fa = list(range(n))
    
    def find(self, x):
        if self._fa[x] != x:
            self._fa[x] = self.find(self._fa[x])            

        return self._fa[x]    
                
    def is_same(self, x, y):
        return self.find(x) == self.find(y)
    
    def merge(self, from_, to):
        x, y = self.find(from_), self.find(to)
        if x == y:
            return
        
        self._fa[x] = y        

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)

        for a, b in pairs:
            uf.merge(a, b)

        dic = defaultdict(list)

        for i in range(n):
            k = uf.find(i)
            dic[k].append(s[i])

        for k in dic.keys():
            dic[k] = sorted(dic[k], reverse = True)

        ans = []
        for i in range(n):
            idx = uf.find(i)
            ans.append(dic[idx].pop())

        return ''.join(ans)



       
# @lc code=end

s = "dcab"
pairs = [[0,3],[1,2]]

# s = "dcab"
# pairs = [[0,3],[1,2],[0,2]]

sol = Solution()
ans = sol.smallestStringWithSwaps(s, pairs)
print(ans)
