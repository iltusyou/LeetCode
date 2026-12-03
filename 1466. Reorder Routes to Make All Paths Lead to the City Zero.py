from collections import defaultdict
from typing import List


class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:    
        
        graph = defaultdict(list)
                
        for from_, to in connections:            
            graph[from_].append((to, 1))            
            graph[to].append((from_, 0))        
        
        def dfs(from_, curr):            
            ans = 0
            for city, s in graph[curr]:
                if city != from_:
                    ans += dfs(curr, city) + s
                                  
            return ans

        ans = dfs(-1, 0)
        return ans





       

n = 6
connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]

sol = Solution()
ans = sol.minReorder(n, connections)
print(ans)