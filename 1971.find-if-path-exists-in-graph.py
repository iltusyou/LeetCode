#
# @lc app=leetcode id=1971 lang=python3
#
# [1971] Find if Path Exists in Graph
#

# @lc code=start
from collections import defaultdict

class UnionFind:
    def __init__(self, n):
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
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:

        uf = UnionFind(n)

        for u, v in edges:
            uf.merge(u, v)
        
        return uf.is_same(source, destination)
                    
    
# @lc code=end

# n = 3
# edges = [[0,1],[1,2],[2,0]]
# source = 0
# destination = 2

n = 6
edges = [[0,1],[0,2],[3,5],[5,4],[4,3]]
source = 0
destination = 5

sol = Solution()
ans = sol.validPath(n, edges, source, destination)
print(ans)